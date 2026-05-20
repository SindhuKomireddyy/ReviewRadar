import streamlit as st
from supabase import create_client
import json

# Connect to Supabase
SUPABASE_URL = "https://YOUR_PROJECT_ID.supabase.co"
SUPABASE_KEY = "YOUR_ANON_KEY"
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

st.title("📦 Manage Products")

# Input for Source Product ID
source_id = st.text_input("Source Product ID")

# Button to fetch details
if st.button("Fetch Product"):
    if source_id:
        result = supabase.table("Products").select("*").eq("source_id", source_id).execute()
        if result.data:
            product = result.data[0]
            st.session_state["product_name"] = product["name"]
            st.session_state["metadata"] = json.dumps(product.get("metadata", {}), indent=2)
            st.success("Product loaded successfully!")
        else:
            st.warning("No product found with that ID.")
    else:
        st.error("Please enter a Source Product ID.")

# Form for adding/editing product
with st.form("product_form"):
    product_name = st.text_input("Product Name", value=st.session_state.get("product_name", ""))
    metadata = st.text_area("Metadata (JSON)", value=st.session_state.get("metadata", "{}"))

    submitted = st.form_submit_button("Add / Update Product")

    if submitted:
        try:
            metadata_json = json.loads(metadata)  # validate JSON
            data = {
                "source_id": source_id,
                "name": product_name,
                "metadata": metadata_json,
            }
            supabase.table("Products").upsert(data).execute()
            st.success("✅ Product saved to Supabase!")
        except json.JSONDecodeError:
            st.error("❌ Invalid JSON in metadata field.")
