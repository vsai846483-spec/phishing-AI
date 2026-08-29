from urllib.parse import urlparse
import re

def extract_features(url):
    features = {}

    # 1. Does it use HTTPS?
    features['uses_https'] = 1 if url.startswith('https') else 0

    # 2. URL length
    features['url_length'] = len(url)

    # 3. Does it contain '@'?
    features['has_at_symbol'] = 1 if '@' in url else 0

    # 4. Does it have an IP address instead of a domain name?
    ip_pattern = r'(\d{1,3}\.){3}\d{1,3}'
    features['has_ip'] = 1 if re.search(ip_pattern, url) else 0

    # 5. Does the domain have a hyphen (common in fake domains)?
    domain = urlparse(url).netloc
    features['has_hyphen'] = 1 if '-' in domain else 0

    # 6. Count of dots in domain (subdomain depth)
    features['dot_count'] = domain.count('.')

    return features


# Test it with a fake phishing-looking URL
test_url = "http://paypal-secure-login.verify-account.xyz/login"
result = extract_features(test_url)
print(result)