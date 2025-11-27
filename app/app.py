import streamlit as st
import requests

st.title("📄Upload Multiple PDFs for Chunking")

# Upload section
uploaded_files = st.file_uploader("Choose PDF files", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    st.write(f"Selected {len(uploaded_files)} file(s):")
    for file in uploaded_files:
        st.write(f"• {file.name}")

    if st.button("🚀 Upload to FastAPI and Chunk"):
        with st.spinner("Uploading..."):
            # Prepare files for multipart/form-data
            files = [("files", (f.name, f, "application/pdf")) for f in uploaded_files]

            # Step 1: Upload PDFs
            upload_resp = requests.post("http://localhost:8000/upload_pdfs/", files=files)

            if upload_resp.status_code == 200:
                st.success("✅ PDFs uploaded successfully!")
                st.json(upload_resp.json())

                # Step 2: Extract uploaded filenames
                uploaded_list = upload_resp.json().get("uploaded_files", [])

                # Step 3: Call /create_chunks/
                chunk_resp = requests.post(
                    "http://localhost:8000/create_chunks/",
                    json={"filenames": uploaded_list}
                )

                if chunk_resp.status_code == 200:
                    st.success("✅ Chunks created and saved to chunks_output.json")
                else:
                    st.error("❌ Chunking failed.")
                    st.write(chunk_resp.text)

            else:
                st.error("❌ Upload failed.")
                st.write(upload_resp.text)
