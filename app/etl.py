import pandas as pd

from app.config import SAMPLE_DATA_PATH
from app.database import init_database, SessionLocal
from app.models import BusinessUnit, FinancialRecord
from app.validation import validate_financial_records, clean_financial_records


def load_csv(csv_path=SAMPLE_DATA_PATH):
    return pd.read_csv(csv_path)


def load_financial_records_to_db(csv_path=SAMPLE_DATA_PATH) -> dict:
    init_database()
    df = load_csv(csv_path)

    validation_errors = validate_financial_records(df)
    if validation_errors:
        raise ValueError("Validation failed: " + "; ".join(validation_errors))

    df = clean_financial_records(df)

    db = SessionLocal()

    try:
        business_unit_lookup = {
            unit.name: unit.id for unit in db.query(BusinessUnit).all()
        }

        existing_record_ids = {
            record_id
            for (record_id,) in db.query(FinancialRecord.external_record_id).all()
        }

        records_to_insert = []
        skipped_duplicates = 0

        for _, row in df.iterrows():
            external_record_id = str(row["external_record_id"])

            if external_record_id in existing_record_ids:
                skipped_duplicates += 1
                continue

            record = FinancialRecord(
                external_record_id=external_record_id,
                transaction_date=row["transaction_date"],
                fiscal_month=str(row["fiscal_month"]),
                business_unit_id=business_unit_lookup[row["business_unit"]],
                category=str(row["category"]),
                sub_category=str(row["sub_category"]),
                record_type=str(row["record_type"]),
                amount=float(row["amount"]),
                source_system=str(row["source_system"]),
            )

            records_to_insert.append(record)

        db.add_all(records_to_insert)
        db.commit()

        total_records = db.query(FinancialRecord).count()

        return {
            "status": "success",
            "inserted_count": len(records_to_insert),
            "skipped_duplicates": skipped_duplicates,
            "total_records_in_database": total_records,
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    result = load_financial_records_to_db()
    print(result)