import streamlit as st
import subprocess

st.title("🔐 SSL/TLS Security Scanner (Summary Mode)")

domain = st.text_input("Enter domain (example: google.com)")

if st.button("Scan"):
    if not domain:
        st.error("Enter a domain")
    else:
        with st.spinner("Scanning..."):
            result = subprocess.run(
                ["python", "-m", "sslyze", domain],
                capture_output=True,
                text=True
            )

        output = result.stdout

        # ---- SUMMARY EXTRACTION ----
        st.success("Scan Completed")

        if "TLS 1.3 Cipher Suites" in output:
            st.write("✅ TLS 1.3 Supported")

        if "TLS 1.2 Cipher Suites" in output:
            st.write("✅ TLS 1.2 Supported")

        if "TLS 1.0 Cipher Suites" in output:
            st.warning("⚠ TLS 1.0 Supported (Weak)")

        if "TLS 1.1 Cipher Suites" in output:
            st.warning("⚠ TLS 1.1 Supported (Weak)")

        if "Heartbleed" in output and "NOT vulnerable" in output:
            st.write("✅ Not vulnerable to Heartbleed")

        if "ROBOT Attack" in output and "NOT vulnerable" in output:
            st.write("✅ Not vulnerable to ROBOT attack")

        if "FAILED - Not compliant" in output:
            st.warning("⚠ Not compliant with Mozilla Intermediate policy")

        st.markdown("---")
        with st.expander("Show full technical output"):
            st.text(output)
