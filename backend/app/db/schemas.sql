create table if not exists roles(
    role_id serial primary key,
    role_name varchar(80) unique not null
);

create table if not exists users(
    user_id serial primary key,
    username varchar(100) not null,
    email varchar(100) unique not null,
    password_hash varchar(255) not null,
    role_id int not null references roles(role_id)
);

create table if not exists customers(
    customer_id serial primary key,
    customer_name varchar(150) not null,
    email varchar(255 )unique,
    phone varchar(20)
);

create table if not exists vendors(
    vendor_id serial primary key,
    vendor_name varchar(150) not null,
    email varchar(255) not null,
    phone varchar(20)
);

create table if not exists products(
    product_id serial primary key,
    product_name varchar(150)not null,
    unit_price numeric(12,2) not null check(unit_price>=0)
);

create table if not exists purchase_orders(
    purchase_order_id serial primary key,
    vendor_id int not null references vendors(vendor_id),
    order_date date not null,
    status varchar(30) not null check (status in('created','approved','completed','cancelled'))
);
create table if not exists purchase_order_items(
    purchase_order_item_id serial primary key,
    purchase_order_id int not null references purchase_orders(purchase_order_id),
    product_id int not null references products(product_id),
    quantity int not null check(quantity>0),
    unique(purchase_order_id, product_id)
);

CREATE TABLE invoices (
    invoice_id SERIAL PRIMARY KEY,
    purchase_order_id INT NOT NULL
    REFERENCES purchase_orders(purchase_order_id),
    invoice_date DATE NOT NULL,
    due_date DATE NOT NULL,
    total_amount NUMERIC(12,2) NOT NULL
        CHECK (total_amount > 0),
    CHECK (due_date >= invoice_date)
);

create table if not exists invoice_items(
    invoice_items_id serial primary key,
    invoice_id int not null references invoices(invoice_id),
    product_id int not null references products(product_id),
    quantity int not null check(quantity > 0),
    unit_price numeric(12,2) not null check(unit_price>=0),
    unique(invoice_id, product_id)
);

create table if not exists payments(
    payment_id serial primary key,
    invoice_id int not null references invoices(invoice_id),
    payment_date date not null,
    amount numeric(12,2) not null check(amount>0),
    payment_method varchar(30)
);