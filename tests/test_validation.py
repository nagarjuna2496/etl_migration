from app.spark_jobs.validation import row_count_validation
def test_row_count_validation():
 assert row_count_validation(1,1)
 assert not row_count_validation(1,2)
