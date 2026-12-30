// A small practice page that behaves like a Salesforce form: fields inside shadow roots, new ids on every load, slow saving.
// Start: node practice-page.js     Open: http://localhost:4315/lightning/o/Lead/new
const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>New Lead</title>
<style>body{font:16px "Segoe UI",Arial;background:#f3f3f3;margin:40px}main{background:#fff;padding:24px;border-radius:8px;max-width:520px}button{margin:16px 8px 0 0;padding:8px 18px}#msg{margin-top:16px;color:#2e844a}</style></head><body>
<main><h1>New Lead</h1><demo-input label="First Name"></demo-input><demo-input label="Last Name" required></demo-input><demo-input label="Company" required></demo-input>
<button id="save">Save</button><button>Save &amp; New</button><div id="msg" role="status"></div></main>
<script>
let n = 100 + Math.floor(Math.random() * 900);
customElements.define('demo-input', class extends HTMLElement {
  connectedCallback() { const id = 'input-' + n++, r = this.attachShadow({ mode: 'open' }), q = this.hasAttribute('required');
    r.innerHTML = '<style>label{display:block;margin-top:12px}input{padding:6px;width:90%}</style><label for="' + id + '">' + (q ? '<abbr title="required">*</abbr>' : '') + this.getAttribute('label') + '</label><input id="' + id + '">'; }
  get value() { return this.shadowRoot.querySelector('input').value.trim(); }
});
document.getElementById('save').onclick = () => { const f = [...document.querySelectorAll('demo-input')], empty = f.filter(x => x.hasAttribute('required') && !x.value), m = document.getElementById('msg');
  m.textContent = ''; setTimeout(() => { m.textContent = empty.length ? 'Complete this field: ' + empty.map(x => x.getAttribute('label')).join(', ') : 'Lead "' + f[1].value + '" was created.'; }, 300 + Math.random() * 2500); };
</script></body></html>`;
require('http').createServer((q, r) => { r.setHeader('content-type', 'text/html; charset=utf-8'); r.end(html); }).listen(4315, '127.0.0.1');
