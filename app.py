import streamlit as st
import pandas as pd

from database import init_db, get_connection, get_stock

# Page setup
st.set_page_config(
    page_title="FactoryFlow",
    page_icon="🏭",
    layout="wide"
)

init_db()

# Sidebar
st.sidebar.title("🏭 FactoryFlow")
st.sidebar.caption("Factory Management System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "NIT Benchmark",
        "Inventory",
        "Sales & Orders",
        "Payments",
        "Audit Log"
    ]
)


# Dashboard
if page == "Dashboard":

    st.title("🏭 FactoryFlow Dashboard")
    st.write("Order-to-Audit Management System")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Flour Stock", f"{get_stock('Flour')} kg")
    col2.metric("Oil Stock", f"{get_stock('Oil')} L")
    col3.metric("Murukku Stock", f"{get_stock('Murukku')} packets")
    col4.metric("Pouches", f"{get_stock('Pouches')} pieces")

    conn = get_connection()

    orders = conn.execute(
        "SELECT COUNT(*) FROM orders"
    ).fetchone()[0]

    invoices = conn.execute(
        "SELECT COUNT(*) FROM invoices"
    ).fetchone()[0]

    payments = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM payments"
    ).fetchone()[0]

    conn.close()

    st.subheader("Business Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Orders", orders)
    col2.metric("Total Invoices", invoices)
    col3.metric("Payments Received", f"₹{payments:,.2f}")


# NIT Benchmark
elif page == "NIT Benchmark":

    st.title("🏭 NIT Benchmark")
    st.write("Murukku Manufacturing Benchmark Details")

    data = {
        "Parameter": [
            "Flour Purchase",
            "Flour Price",
            "Planned Production",
            "Good Packets",
            "Damaged Packets",
            "Oil Used",
            "Spice Used",
            "Pouches Used",
            "Cartons Used",
            "Labour Cost",
            "Power Cost",
            "Retailer A Order",
            "Distributor B Order",
            "Invoice Amount",
            "Payment Received"
        ],

        "Value": [
            "60 kg",
            "₹45/kg",
            "200 packets",
            "188 packets",
            "6 packets",
            "10.5 litres",
            "1.2 kg",
            "194 pieces",
            "9 pieces",
            "₹1,200",
            "₹600",
            "150 packets",
            "120 packets",
            "₹7,875",
            "₹4,000"
        ]
    }

    st.dataframe(
        pd.DataFrame(data),
        use_container_width=True,
        hide_index=True
    )

    st.info("This page displays benchmark information only. No database changes are made.")


# Inventory
elif page == "Inventory":

    st.title("📦 Inventory Management")

    items = [
        ("Flour", "kg"),
        ("Oil", "litres"),
        ("Spice", "kg"),
        ("Pouches", "pieces"),
        ("Cartons", "pieces"),
        ("Murukku", "packets")
    ]

    data = []

    for name, unit in items:

        data.append({
            "Item": name,
            "Available Stock": get_stock(name),
            "Unit": unit
        })

    st.dataframe(
        pd.DataFrame(data),
        use_container_width=True,
        hide_index=True
    )


# Sales and Orders
elif page == "Sales & Orders":

    st.title("🛒 Sales & Orders")

    conn = get_connection()

    orders = pd.read_sql_query(
        "SELECT * FROM orders",
        conn
    )

    invoices = pd.read_sql_query(
        "SELECT * FROM invoices",
        conn
    )

    conn.close()

    st.subheader("Customer Orders")
    st.dataframe(orders, use_container_width=True, hide_index=True)

    st.subheader("Invoices")
    st.dataframe(invoices, use_container_width=True, hide_index=True)


# Payments
elif page == "Payments":

    st.title("💰 Payment Management")

    conn = get_connection()

    payments = pd.read_sql_query(
        "SELECT * FROM payments",
        conn
    )

    conn.close()

    st.subheader("Payment Records")

    st.dataframe(
        payments,
        use_container_width=True,
        hide_index=True
    )

    total = payments["amount"].sum() if not payments.empty else 0

    st.metric("Total Payments Received", f"₹{total:,.2f}")


# Audit Log
elif page == "Audit Log":

    st.title("📋 Audit Log")

    conn = get_connection()

    logs = pd.read_sql_query(
        "SELECT * FROM audit_logs",
        conn
    )

    conn.close()

    st.dataframe(
        logs,
        use_container_width=True,
        hide_index=True
    )
