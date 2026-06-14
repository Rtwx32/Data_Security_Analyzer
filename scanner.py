import pandas as pd


def ingest_network_data():
    raw_data = [
        {"port": 21, "service": "ftp", "version": "vsftpd 2.3.4", "status": "open", "traffic_mb": 450},
        {"port": 22, "service": "ssh", "version": "OpenSSH 8.2p1", "status": "open", "traffic_mb": 120},
        {"port": 80, "service": "http", "version": "Apache httpd 2.4.41", "status": "open", "traffic_mb": 3500},
        {"port": 443, "service": "https", "version": "Apache httpd 2.4.41", "status": "open", "traffic_mb": 8900},
    ]
    return pd.DataFrame(raw_data)


if __name__ == "__main__":
    df = ingest_network_data()
    print(df.to_string(index=False))
