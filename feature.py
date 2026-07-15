import tldextract

def extract_features(url):
    features = []
    features.append(len(url))           # URL length
    features.append(url.count('.'))     # Number of dots
    features.append(url.count('-'))     # Number of dashes
    features.append(url.count('@'))     # Number of @
    features.append(1 if 'https' in url else 0)  # HTTPS yes/no

    domain = tldextract.extract(url)
    features.append(len(domain.subdomain))  # Subdomain length

    return features

# Test karo ek URL
if __name__ == "__main__":
    test_url = "http://secure-paypal-login.com"
    print(extract_features(test_url))
