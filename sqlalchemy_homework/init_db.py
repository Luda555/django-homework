from database import Base, engine, init_db
import models


if __name__ == "__main__":
    init_db()

    print("\nCreated database tables:")
    for table_name in Base.metadata.tables:
        print(f"- {table_name}")