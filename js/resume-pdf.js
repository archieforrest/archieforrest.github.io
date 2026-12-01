/* Builds a resume PDF from the Resume section of the home page.
   Whatever is in the Resume section (and the contact info below) is what goes in the PDF,
   so updating the website automatically updates the PDF. */
(function () {
  const btn = document.getElementById('resume-download');
  if (!btn) return;

  const clean = t => (t || '').replace(/\s+/g, ' ').trim()
    .replace(/[‘’]/g, "'").replace(/[“”]/g, '"')
    .replace(/→/g, '->').replace(/↗/g, '');

  btn.addEventListener('click', e => {
    e.preventDefault();
    const { jsPDF } = window.jspdf;
    const doc = new jsPDF({ unit: 'pt', format: 'letter' });
    const W = doc.internal.pageSize.getWidth(), H = doc.internal.pageSize.getHeight();
    const M = 54, colL = M, colR = W - M, labelW = 120, bodyX = M + labelW, bodyW = colR - bodyX;
    let y = M;

    const ensure = need => { if (y + need > H - M) { doc.addPage(); y = M; } };
    const text = (str, x, size, style, color, opts) => {
      doc.setFont('helvetica', style || 'normal'); doc.setFontSize(size);
      doc.setTextColor(...(color || [0, 0, 0])); doc.text(str, x, y, opts);
    };
    const wrap = (str, x, width, size, style, color, lh) => {
      doc.setFont('helvetica', style || 'normal'); doc.setFontSize(size);
      const lines = doc.splitTextToSize(str, width);
      lines.forEach(l => { ensure(lh); text(l, x, size, style, color); y += lh; });
    };

    // ---- Header: name + contact line ----
    const name = clean(document.querySelector('.hero h1')?.textContent) || 'Archibald Forrest';
    text(name, colL, 26, 'bold'); y += 18;
    const roles = [...document.querySelectorAll('.roles li')].map(li => clean(li.textContent)).join('  /  ');
    if (roles) { y += 4; text(roles, colL, 10.5, 'normal', [90, 90, 90]); y += 16; }

    const email = document.querySelector('a.email');
    const tel = document.querySelector('footer a[href^="tel:"]');
    const contact = [email && clean(email.textContent), tel && clean(tel.textContent), 'Salt Lake City, Utah'].filter(Boolean).join('   |   ');
    text(contact, colL, 9.5, 'normal', [60, 60, 60]); y += 13;
    // Portfolio address shown on the PDF (change it here if your domain changes)
    text('www.archibaldforrest.design', colL, 9.5, 'normal', [60, 60, 60]);
    y += 18;
    doc.setDrawColor(0); doc.setLineWidth(1); doc.line(colL, y, colR, y); y += 22;

    // ---- Sections: one per block in the Resume section ----
    document.querySelectorAll('#resume .cv-block').forEach(block => {
      const label = clean(block.querySelector('h3')?.textContent);
      ensure(40);
      const top = y;
      text(label.toUpperCase(), colL, 8.5, 'bold', [110, 110, 110]);

      const items = block.querySelectorAll('.cv-item');
      if (items.length) {
        items.forEach((it, i) => {
          const role = clean(it.querySelector('.role')?.textContent);
          const date = clean(it.querySelector('.date')?.textContent);
          const org = clean(it.querySelector('.org')?.textContent);
          const desc = clean(it.querySelector('p')?.textContent);
          ensure(30);
          if (i === 0) y = top;
          doc.setFont('helvetica', 'bold'); doc.setFontSize(10.5);
          const roleLines = doc.splitTextToSize(role, bodyW - 120);
          roleLines.forEach((l, k) => { text(l, bodyX, 10.5, 'bold'); if (k === 0 && date) text(date, colR, 9.5, 'normal', [90, 90, 90], { align: 'right' }); y += 13; });
          if (org) wrap(org, bodyX, bodyW, 9.5, 'normal', [90, 90, 90], 12);
          if (desc) { y += 2; wrap(desc, bodyX, bodyW, 9.5, 'normal', [30, 30, 30], 12.5); }
          y += 10;
        });
      } else {
        const tags = [...block.querySelectorAll('.tags span')].map(t => clean(t.textContent)).join(', ');
        y = top;
        wrap(tags, bodyX, bodyW, 9.5, 'normal', [30, 30, 30], 12.5);
        y += 10;
      }
      y += 6;
      ensure(10);
      doc.setDrawColor(220); doc.setLineWidth(.5); doc.line(colL, y - 8, colR, y - 8); y += 8;
    });

    doc.save(name.replace(/\s+/g, '-') + '-Resume.pdf');
  });
})();
