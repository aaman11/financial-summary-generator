import re, json, sys

def extract_kpis(text):
    # Simple regex heuristics for demo purposes
    kpis = {}
    m = re.search(r'Revenue\s*[:\-]\s*\$?([0-9,]+\.?[0-9]*)', text, re.IGNORECASE)
    if m:
        kpis['revenue'] = m.group(1).replace(',', '')
    m = re.search(r'EBITDA\s*[:\-]\s*\$?([0-9,]+\.?[0-9]*)', text, re.IGNORECASE)
    if m:
        kpis['ebitda'] = m.group(1).replace(',', '')
    return kpis

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python extract_kpis.py path/to/report.txt')
        sys.exit(1)
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        t = f.read()
    print(json.dumps(extract_kpis(t), indent=2))
