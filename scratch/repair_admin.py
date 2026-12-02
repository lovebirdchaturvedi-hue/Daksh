import codecs

with codecs.open('admin.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix import
text = text.replace(
    'getFirestore, initializeFirestore,\n  collection,\n  getDocs,\n  doc,\n  updateDoc,\n  deleteDoc,\n  query,\n  limit, enableIndexedDbPersistence',
    'getFirestore,\n  collection,\n  getDocs,\n  doc,\n  updateDoc,\n  deleteDoc,\n  query,\n  limit'
)

# Fix query
text = text.replace('limit, enableIndexedDbPersistence(500)', 'limit(500)')

# Ensure getFirestore(app) is clean
if 'initializeFirestore(' in text:
    import re
    text = re.sub(r'initializeFirestore\(app[^)]*\)', 'getFirestore(app)', text)

with codecs.open('admin.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("Repaired admin.html query and imports!")
