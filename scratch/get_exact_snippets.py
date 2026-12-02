with open('membership.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx1 = text.find('function initiatePayment')
idx2 = text.find('async function initiateRazorpay')
idx3 = text.find('urlParams.get')

with open('scratch/exact_snippets.txt', 'w', encoding='utf-8') as out:
    out.write("--- initiatePayment ---\n")
    out.write(text[idx1:idx1+400] + "\n\n")
    out.write("--- initiateRazorpay ---\n")
    out.write(text[idx2:idx2+1800] + "\n\n")
    out.write("--- urlParams ---\n")
    out.write(text[idx3-100:idx3+300] + "\n\n")

print("Saved exact snippets to scratch/exact_snippets.txt")
