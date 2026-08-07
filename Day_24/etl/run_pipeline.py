from .load_customers import load_customers
from .load_products import load_products
from .load_stores import load_stores
from .load_sales_fact import load_sales
from .scd_customer import load_customer_scd


def main():
    print("=" * 60)
    print("Starting Data Warehouse ETL Pipeline")
    print("=" * 60)

    print("\nLoading Customer Dimension...")
    load_customers()

    print("\nLoading Product Dimension...")
    load_products()

    print("\nLoading Store Dimension...")
    load_stores()

    print("\nApplying SCD Type 2...")
    load_customer_scd()

    print("\nLoading Sales Fact...")
    load_sales()

    print("\nETL Pipeline Completed Successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()