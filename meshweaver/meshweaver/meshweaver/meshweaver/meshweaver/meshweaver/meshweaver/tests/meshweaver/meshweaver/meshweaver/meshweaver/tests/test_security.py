from meshweaver.security import TaskSecurityManager

def test_hmac_signing():
    manager = TaskSecurityManager("secret-cluster-token")
    sample_data = b"compute_matrix_multiplication"
    sig = manager.sign_payload(sample_data)

    assert manager.verify_payload(sample_data, sig) is True
    assert manager.verify_payload(b"tampered_data", sig) is False
    print("Security verification test passed successfully!")

if __name__ == "__main__":
    test_hmac_signing()
Use code with caution.
