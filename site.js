'use strict';
const data = window.GUIDE_DATA;
const escapeHtml = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const link = value => value && /^https:\/\//.test(value) ? `<a href="${escapeHtml(value)}" target="_blank" rel="noopener noreferrer">${escapeHtml(value)}</a>` : '未留存可核對的上游網址，不推測來源。';
const copyBlock = (text, label) => `<div class="copy-head"><span>${label}</span><button type="button" class="copy">複製</button></div><pre tabindex="0">${escapeHtml(text)}</pre>`;
const entries = [
  ...data.tools.map(t => ({...t,kindKey:'tool',group:'工具與服務',prompt:t.command,outcome:t.expected,note:t.status})),
  ...data.skills.map(s => ({...s,kindKey:'skill',kind:s.group}))
];
document.querySelector('#skill-count').textContent = data.skills.length;
document.querySelector('#tool-count').textContent = data.tools.length;
document.querySelector('#cards').innerHTML = entries.map(e => {
  const paths = e.kindKey === 'skill' ? e.installPaths : e.installPaths.map(p=>`${p.label}：${p.path}`);
  const steps = e.steps?.length ? `<h3>操作步驟</h3><ol>${e.steps.map(s=>`<li>${escapeHtml(s)}</li>`).join('')}</ol>` : '';
  return `<details class="entry" id="${e.kindKey}-${escapeHtml(e.kindKey==='skill'?e.name.replace(/[^\w-]/g,'-'):e.id)}" data-kind="${e.kindKey}" data-group="${escapeHtml(e.group)}"><summary><span><span class="entry-title">${escapeHtml(e.title)}</span><span class="entry-name">${escapeHtml(e.name||e.id)}</span><span class="entry-purpose">${escapeHtml(e.purpose)}</span></span><span class="kind">${escapeHtml(e.kind)}</span></summary><div class="entry-body">${e.scenario?`<h3>使用情境</h3><p>${escapeHtml(e.scenario)}</p>`:''}${copyBlock(e.prompt,e.kindKey==='skill'?'可貼給 Codex 的提示詞':'操作範例，請在自己的環境執行')}${steps}<h3>預期得到</h3><p>${escapeHtml(e.outcome)}</p><h3>使用條件與驗證範圍</h3><p>${escapeHtml(e.note)}</p>${e.kindKey==='tool'&&e.observed!==e.note?`<p>${escapeHtml(e.observed)}</p>`:''}<div class="source"><h3>官方來源</h3><p>${link(e.source)}</p><h3>安裝位置參考</h3><ul>${paths.map(p=>`<li><code>${escapeHtml(p)}</code></li>`).join('')}</ul><p>~ 代表使用者家目錄。安裝位置是參考，不是公開網站上的可執行路徑。</p></div></div></details>`;
}).join('');
const cards = [...document.querySelectorAll('.entry')];
const haystacks = entries.map(e=>JSON.stringify(e).toLocaleLowerCase());
const groupSelect = document.querySelector('#group');
for (const group of [...new Set(entries.map(e=>e.group))].sort()) {
  const option = document.createElement('option'); option.value=group; option.textContent=group; groupSelect.append(option);
}
const search = document.querySelector('#search');
const kindSelect = document.querySelector('#kind');
function filter() {
  const words = search.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);
  let count=0;
  cards.forEach((card,i)=>{
    const match=(kindSelect.value==='all'||card.dataset.kind===kindSelect.value)&&(groupSelect.value==='all'||card.dataset.group===groupSelect.value)&&words.every(w=>haystacks[i].includes(w));
    card.hidden=!match; if(match)count++;
  });
  document.querySelector('#result-count').textContent=`顯示 ${count}／${entries.length} 筆`;
  document.querySelector('#empty').hidden=count!==0;
}
search.addEventListener('input',filter);kindSelect.addEventListener('change',filter);groupSelect.addEventListener('change',filter);filter();
document.querySelector('#cards').addEventListener('click',async event=>{
  const button=event.target.closest('button.copy');if(!button)return;
  const text=button.closest('.copy-head').nextElementSibling.textContent;
  try {await navigator.clipboard.writeText(text);document.querySelector('#copy-status').textContent='已複製，可貼到自己的專案使用。';button.textContent='已複製';}
  catch {document.querySelector('#copy-status').textContent='瀏覽器未允許自動複製，請選取範例文字後手動複製。';}
});
function revealTarget(){const target=document.getElementById(location.hash.slice(1));if(target?.classList.contains('entry')){if(target.hidden){search.value='';kindSelect.value='all';groupSelect.value='all';filter();}target.open=true;target.scrollIntoView();}}
window.addEventListener('hashchange',revealTarget);revealTarget();
