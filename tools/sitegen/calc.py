"""The paver calculator: its list of blocks, its table and its script, shared by the English and the Hindi page.
The counts per square foot are the product pages' own (PRODUCTS), so every page gives the same answer for the same area."""
import json, math
from .products import P

# product, name in the list: English, Hindi
CALC = [("rectangular", "Rectangular 200×100 mm", "रेक्टैंगुलर 200×100 mm"), ("zigzag", "Zig-Zag (Uni) interlocking", "ज़िग-ज़ैग (यूनी) इंटरलॉकिंग"), ("ishape", "I-Shape (Behaton)", "आई-शेप (बेहटन)"),
        ("square", "Square 200×200 mm", "स्क्वेयर 200×200 mm"), ("hexagon", "Hexagon", "हेक्सागन"), ("cosmic", "Cosmic interlocking", "कॉस्मिक इंटरलॉकिंग"), ("tiles", "Paver tiles 300×300 mm", "पेवर टाइल्स 300×300 mm")]
def calc_options(hi=False): return "".join(f'<option value="{P(i)["per"]:g}">{h if hi else en}</option>' for i, en, h in CALC)
def calc_table(root, hi=False):
    """How many cover 1 sq ft, 100 sq ft with 5% extra, and 1 square metre."""
    base = f'{root}{"hi/" if hi else ""}products/'
    rows = "".join(f'<tr><th scope="row"><a class="link" href="{base}{P(i)["slug"]}/">{h if hi else en}</a></th><td>{P(i)["per"]:g}</td><td>{math.ceil(105 * P(i)["per"] - 1e-6)}</td><td>{round(P(i)["per"] * 10.7639)}</td></tr>' for i, en, h in CALC)
    heads = ("ब्लॉक", "1 वर्ग फ़ुट में", "100 वर्ग फ़ुट के लिए, 5% ज़्यादा", "1 वर्ग मीटर में") if hi else ("Block", "Per sq ft", "For 100 sq ft, 5% extra", "Per sq m")
    return f'<div class="tbl"><table class="spec"><thead><tr>{"".join(f"<th scope=col>{x}</th>" for x in heads)}</tr></thead><tbody>{rows}</tbody></table></div>'

def calc_script(hi=False):
    """The sums on the calculator page, the same in both languages. A size that cannot be right gives no count, and the button then asks for help instead."""
    T = (dict(ask="नमस्ते Satyam Pavers, मुझे {s} वर्ग फ़ुट के लिए लगभग {n} ब्लॉक ({b}) चाहिए। कृपया पक्की गिनती बताएँ।", help="नमस्ते Satyam Pavers, मुझे पेवर ब्लॉक की गिनती में मदद चाहिए।",
              zero="लंबाई और चौड़ाई भरें, गिनती अपने आप दिखेगी।", big="यह एरिया बहुत बड़ा है। लंबाई, चौड़ाई और इकाई जाँच लें।") if hi else
         dict(ask="Hello Satyam Pavers, I need about {n} blocks ({b}) for {s} sq ft. Please confirm the count.", help="Hello Satyam Pavers, please help me count paver blocks for my site.",
              zero="Enter a length and a width to see the count.", big="That is a very large area. Please check the length, the width and the unit."))
    return "<script>(()=>{const T=" + json.dumps(T, ensure_ascii=False, separators=(",", ":")) + """,f=document.getElementById("calc"),$=i=>document.getElementById(i),show=v=>v.toLocaleString("en-IN"),size=i=>Math.max(0,+i.value||0);
function run(){const a=size(f.l)*size(f.w),m=f.u.value==="m",q=m?a*10.7639:a,s=Math.round(q),ok=s>0&&s<=5e6,n=show(Math.ceil(q*f.b.value*1.05-1e-6));
$("c-blocks").textContent=ok?n:"–";$("c-sqft").textContent=ok?show(s):"–";$("c-sqm").textContent=ok?show(+(m?a:a*.092903).toFixed(1)):"–";$("c-note").textContent=ok?"":s>0?T.big:T.zero;
$("c-wa").href="https://wa.me/"+f.dataset.wa+"?text="+encodeURIComponent(ok?T.ask.replace("{n}",n).replace("{b}",f.b.selectedOptions[0].text).replace("{s}",show(s)):T.help)}
f.addEventListener("input",run);run()})()</script>
"""
