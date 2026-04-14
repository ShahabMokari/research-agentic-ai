import os

# Get the path of the custom certificate from the environment variable
cert_file_path = os.getenv("SSL_CERT_FILE")


# Check if the environment variable was set and the file exists
if cert_file_path and os.path.exists(cert_file_path):
    with open(cert_file_path, "r") as cert_file:
        # Read the contents of the file
        cert_data = cert_file.read()
        # Print the contents of the certificate
        print(cert_data)
else:
    print("Certificate file not found. Check the SSL_CERT_FILE environment variable.")

print("done")