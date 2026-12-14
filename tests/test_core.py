from __future__ import annotations
import unittest
from identitystrike.correlation import correlate_events
from identitystrike.enrichment import enrich_correlations
from identitystrike.events import normalise_event, validate_event
from identitystrike.graph import find_membership_paths
from identitystrike.metrics import evaluate_findings


def event(event_id: str, timestamp: str, sid: str = "S-1-5-21-100") -> dict:
    return {
        "event_record_id": event_id, "event_source": "windows_security", "event_id": 4624,
        "timestamp_utc": timestamp, "computer_name": "WKS01",
        "subject": {"account_name": "alice", "account_sid": sid, "domain": "LAB"},
        "target": {}, "activity": {"category": "authentication", "action": "logon_success"},
        "source_record": {"channel": "Security", "record_id": event_id},
    }


class EventTests(unittest.TestCase):
    def test_normalises_offset_to_utc_without_mutating_input(self):
        original = event("e1", "2026-01-01T01:00:00+01:00")
        result = normalise_event(original)
        self.assertEqual(result["timestamp_utc"], "2026-01-01T00:00:00Z")
        self.assertEqual(original["timestamp_utc"], "2026-01-01T01:00:00+01:00")
    def test_rejects_timezone_naive_timestamp(self):
        self.assertTrue(any("timezone" in error for error in validate_event(event("e1", "2026-01-01T00:00:00"))))
    def test_rejects_missing_required_fields(self):
        self.assertTrue(validate_event({"event_record_id": "e1"}))


class CorrelationTests(unittest.TestCase):
    def test_correlates_shared_sid_within_window(self):
        result = correlate_events([event("e1", "2026-01-01T00:00:00Z"), event("e2", "2026-01-01T00:02:00Z")], window_seconds=180)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["event_record_ids"], ["e1", "e2"])
        self.assertIn("sid", result[0]["matching_fields"])
    def test_does_not_correlate_outside_window(self):
        result = correlate_events([event("e1", "2026-01-01T00:00:00Z"), event("e2", "2026-01-01T00:10:00Z")], window_seconds=60)
        self.assertEqual(result, [])
    def test_rejects_negative_window(self):
        with self.assertRaises(ValueError): correlate_events([], window_seconds=-1)

    def test_rejects_duplicate_event_record_ids(self):
        records = [event("same", "2026-01-01T00:00:00Z"), event("same", "2026-01-01T00:01:00Z")]
        with self.assertRaises(ValueError):
            correlate_events(records)

    def test_related_identity_can_link_group_change_events(self):
        first = event("e1", "2026-01-01T00:00:00Z", sid="S-1-5-21-actor")
        second = event("e2", "2026-01-01T00:01:00Z", sid="S-1-5-21-other")
        second["related_identities"] = [{"account_sid": "S-1-5-21-actor"}]
        result = correlate_events([first, second])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["correlation_type"], "shared_identity")

    def test_rejects_boolean_event_id(self):
        record = event("e1", "2026-01-01T00:00:00Z")
        record["event_id"] = True
        self.assertTrue(any("event_id" in message for message in validate_event(record)))



class EnrichmentTests(unittest.TestCase):
    def test_matches_sid_and_records_snapshot_limitations(self):
        events = [event("e1", "2026-01-01T00:00:00Z")]
        correlations = [{"correlation_id": "c1", "event_record_ids": ["e1"]}]
        identities = [{"identity_id": "i1", "object_sid": "S-1-5-21-100", "object_guid": "guid-1", "account_name": "alice", "object_type": "user", "enabled": True}]
        result = enrich_correlations(events, correlations, identities, directory_snapshot_id="snap-1")
        self.assertEqual(result[0]["identity_references"][0]["match_method"], "sid")
        self.assertEqual(result[0]["directory_snapshot_id"], "snap-1")
        self.assertTrue(result[0]["limitations"])

    def test_rejects_ambiguous_duplicate_sid(self):
        identities = [
            {"identity_id": "i1", "object_sid": "S-1-5-21-100"},
            {"identity_id": "i2", "object_sid": "s-1-5-21-100"},
        ]
        with self.assertRaises(ValueError):
            enrich_correlations([], [], identities, directory_snapshot_id="snap")

    def test_does_not_fall_back_to_account_name_when_sid_is_unmatched(self):
        records = [event("e1", "2026-01-01T00:00:00Z", sid="S-1-5-21-unknown")]
        correlations = [{"correlation_id": "c1", "event_record_ids": ["e1"]}]
        identities = [{
            "identity_id": "i1", "object_sid": "S-1-5-21-known",
            "account_name": "alice", "domain": "LAB",
        }]
        result = enrich_correlations(records, correlations, identities, directory_snapshot_id="snap")
        self.assertEqual(result[0]["identity_references"], [])

    def test_uses_domain_qualified_name_only_when_stronger_ids_absent(self):
        record = event("e1", "2026-01-01T00:00:00Z")
        record["subject"] = {"account_name": "alice", "domain": "LAB"}
        identities = [{
            "identity_id": "i1", "account_name": "alice",
            "domain": "lab", "object_type": "user",
        }]
        result = enrich_correlations(
            [record], [{"correlation_id": "c1", "event_record_ids": ["e1"]}],
            identities, directory_snapshot_id="snap",
        )
        self.assertEqual(result[0]["identity_references"][0]["match_method"], "domain_qualified_account_name")

    def test_enriches_related_identity_references(self):
        records = [event("e1", "2026-01-01T00:00:00Z")]
        records[0]["related_identities"] = [{"account_sid": "S-1-5-21-200"}]
        identities = [{"identity_id": "i2", "object_sid": "S-1-5-21-200", "account_name": "bob"}]
        result = enrich_correlations(records, [{"correlation_id": "c1", "event_record_ids": ["e1"]}], identities, directory_snapshot_id="snap")
        self.assertEqual(result[0]["identity_references"][0]["identity_id"], "i2")


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.identities = [
            {"identity_id":"u1","object_type":"user"},
            {"identity_id":"g1","object_type":"group"},
            {"identity_id":"g2","object_type":"group"},
        ]
        self.relationships = [
            {"source_identity_id":"u1","relationship_type":"member_of","target_identity_id":"g1"},
            {"source_identity_id":"g1","relationship_type":"member_of","target_identity_id":"g2"},
        ]
    def test_finds_nested_membership_chain(self):
        result = find_membership_paths(self.identities, self.relationships, target_group_ids=["g2"])
        self.assertEqual(result[0]["identity_path"], ["u1","g1","g2"])
        self.assertEqual(result[0]["path_length"], 2)
    def test_rejects_non_group_target(self):
        with self.assertRaises(ValueError):
            find_membership_paths(self.identities, self.relationships, target_group_ids=["u1"])
    def test_respects_max_depth(self):
        result = find_membership_paths(self.identities, self.relationships, target_group_ids=["g2"], max_depth=1)
        self.assertEqual(result, [])
    def test_rejects_duplicate_identity_ids(self):
        with self.assertRaises(ValueError):
            find_membership_paths(self.identities + [self.identities[0]], self.relationships, target_group_ids=["g2"])


class MetricsTests(unittest.TestCase):
    def test_computes_confusion_matrix_and_scores(self):
        truth = [{"scenario_id":"a","relevant":True},{"scenario_id":"b","relevant":False},{"scenario_id":"c","relevant":True}]
        pred = [{"scenario_id":"a","relevant":True},{"scenario_id":"b","relevant":True},{"scenario_id":"c","relevant":False}]
        result = evaluate_findings(pred, truth)
        self.assertEqual((result["true_positive"],result["false_positive"],result["false_negative"],result["true_negative"]),(1,1,1,0))
        self.assertAlmostEqual(result["accuracy"],1/3)
        self.assertAlmostEqual(result["precision"],0.5)
        self.assertAlmostEqual(result["recall"],0.5)
        self.assertAlmostEqual(result["f1"],0.5)
    def test_rejects_mismatched_scenario_sets(self):
        with self.assertRaises(ValueError):
            evaluate_findings([{"scenario_id":"a","relevant":True}], [{"scenario_id":"b","relevant":True}])
    def test_rejects_duplicate_scenario_ids(self):
        records=[{"scenario_id":"a","relevant":True},{"scenario_id":"a","relevant":False}]
        with self.assertRaises(ValueError): evaluate_findings(records, records)
    def test_rejects_empty_evaluation(self):
        with self.assertRaises(ValueError): evaluate_findings([], [])


if __name__ == "__main__":
    unittest.main()
