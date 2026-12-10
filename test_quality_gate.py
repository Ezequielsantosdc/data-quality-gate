from quality_gate import validate_csv


def test_sample_file_passes():
    report = validate_csv("sample_shipments.csv")
    assert report.passed
    assert report.rows == 3


def test_missing_value_fails(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("shipment_id,status,freight_cost\nS1,delivered,\n", encoding="utf-8")
    assert not validate_csv(path).passed
