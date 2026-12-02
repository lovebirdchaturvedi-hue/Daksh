import re

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

target = """          <div style="width:1px;height:30px;background:rgba(212,175,55,0.3);"></div>\\
          <div style="display:flex;flex-direction:column;align-items:center;gap:3px;">\\
            <span style="color:#22c55e;font-size:11px;font-weight:900;">✅ MSME</span>\\
            <span style="col  

  <!-- QUICK RFQ MODAL -->"""

replacement = """          <div style="width:1px;height:30px;background:rgba(212,175,55,0.3);"></div>
          <div style="display:flex;flex-direction:column;align-items:center;gap:3px;">
            <span style="color:#22c55e;font-size:11px;font-weight:900;">✅ MSME</span>
            <span style="color:#94a3b8;font-size:9px;letter-spacing:1px;">REGISTERED</span>
          </div>
        </div>
      `;
      hero.parentNode.insertBefore(strip, hero.nextSibling);
    }
  }
</script>

  <!-- QUICK RFQ MODAL -->"""

# Also convert strip.innerHTML = '\ into backtick template literal
strip_init_old = "strip.innerHTML = '\\\n        <div"
strip_init_new = "strip.innerHTML = `\n        <div"

if strip_init_old in c:
    c = c.replace(strip_init_old, strip_init_new)

# Remove all trailing backslashes inside that block
c = c.replace(target, replacement)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Repaired dangling script in index.html!")
