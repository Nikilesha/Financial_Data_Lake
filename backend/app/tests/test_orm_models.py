from backend.app.db.base import Base
from backend.app.db.orm_models import Customer, Vendor,Product,PurchaseOrder,PurchaseOrderItem,Invoice,InvoiceItem,Payment


def test_customer_table_registered():
    assert "customers" in Base.metadata.tables

def test_vendor_table_registered():
    assert "vendors" in Base.metadata.tables

def test_product_table_registered():
    assert "products" in Base.metadata.tables

def test_purchase_order_table_registered():
    assert "purchase_orders" in Base.metadata.tables

def test_purchase_order_item_table_registered():
    assert "purchase_order_items" in Base.metadata.tables

def test_invoice_table_registered():
    assert "invoices" in Base.metadata.tables

def test_invoice_item_table_registered():
    assert "invoice_items" in Base.metadata.tables

def test_payment_table_registered():
    assert "payments" in Base.metadata.tables

def test_role_table_registered():
    assert "roles" in Base.metadata.tables

def test_user_table_registered():
    assert "users" in Base.metadata.tables

def test_customer_columns():
    columns = Base.metadata.tables["customers"].columns
    assert "customer_id" in columns
    assert "customer_name" in columns
    assert "email" in columns
    assert "phone" in columns

def test_vendor_columns():
    columns = Base.metadata.tables["vendors"].columns
    assert "vendor_id" in columns
    assert "vendor_name" in columns
    assert "email" in columns
    assert "phone" in columns

def test_product_columns():
    columns = Base.metadata.tables["products"].columns
    assert "product_id" in columns
    assert "product_name" in columns
    assert "unit_price" in columns

def test_purchase_order_foreign_key():
    table = Base.metadata.tables["purchase_orders"]
    foreign_keys = list(table.foreign_keys)

    assert any(
        fk.target_fullname == "vendors.vendor_id"
        for fk in foreign_keys
    )

def test_purchase_order_item_foreign_keys():
    table = Base.metadata.tables["purchase_order_items"]
    targets = {
        fk.target_fullname for fk in table.foreign_keys
    }

    assert "purchase_orders.purchase_order_id" in targets
    assert "products.product_id" in targets

def test_invoice_foreign_key():
    table = Base.metadata.tables["invoices"]

    assert any(
        fk.target_fullname == "purchase_orders.purchase_order_id"
        for fk in table.foreign_keys
    )

def test_invoice_item_foreign_key():
    table = Base.metadata.tables["invoice_items"]
    targets = {
        fk.target_fullname for fk in table.foreign_keys 
    }

    assert "invoices.invoice_id" in targets
    assert "products.product_id" in targets

def test_payment_foreign_key():
    table = Base.metadata.tables["payments"]
    assert any(
        fk.target_fullname == "invoices.invoice_id"
        for fk in table.foreign_keys
    )

def test_payment_amount_column():
    columns = Base.metadata.tables["payments"].columns

    assert "amount" in columns
    assert "payment_date" in columns
    assert "payment_method" in columns


def test_role_column():
    columns = Base.metadata.tables["roles"].columns
    assert "role_id" in columns
    assert "role_name" in columns

def test_role_name_is_unique():
    column = Base.metadata.tables["roles"].columns["role_name"]

    assert column.unique is True
    assert column.nullable is False

def test_user_column():
    columns = Base.metadata.tables["users"].columns

    assert "user_id" in columns
    assert "username" in columns
    assert "email" in columns
    assert "password_hash" in columns
    assert "role_id" in columns

def test_user_email_is_unique():
    columns = Base.metadata.tables["users"].columns["email"]

    assert columns.unique is True
    assert columns.nullable is False

def test_user_role_foreign_key():
    table = Base.metadata.tables["users"]

    assert any(
        fk.target_fullname == "roles.role_id"
        for fk in table.foreign_keys
    )
    