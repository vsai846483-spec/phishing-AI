from urllib.parse import urlparse


def extract_features(url):

    parsed = urlparse(url)

    features = {
        "url_length": len(url),
        "hostname_length": len(parsed.netloc),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_digits": sum(c.isdigit() for c in url),
        "num_special_chars": sum(not c.isalnum() for c in url),
        "has_https": int(parsed.scheme == "https"),
        "has_at_symbol": int("@" in url),
        "has_login_word": int("login" in url.lower()),
        "has_verify_word": int("verify" in url.lower()),
    }

    return features