def rule_based_invoice_agent(invoice_amount, vendor_verified):
    if not vendor_verified:
        return "Flag for manual review"
    elif invoice_amount < 50000:
        return "Auto-approved"
    else:
        return "Send for manager approval"

print(rule_based_invoice_agent(42000, True))
