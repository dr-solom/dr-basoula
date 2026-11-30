/* سجل الأخطاء: خد بالك يا دكتور */
const MKEY = 'basoula.mistakes.v1';

export const Mistakes = {
  load() { try { return JSON.parse(localStorage.getItem(MKEY)) || []; } catch (e) { return []; } },
  save(list) { try { localStorage.setItem(MKEY, JSON.stringify(list.slice(-600))); } catch (e) { } },
  add(book, entry) {
    const list = this.load();
    const sig = book + '|' + entry.q.slice(0, 80);
    const old = list.find(x => x.sig === sig);
    if (old) { old.t = Date.now(); old.tries = (old.tries || 1) + 1; old.chosen = entry.chosen; }
    else list.push(Object.assign({ sig, book, t: Date.now(), tries: 1 }, entry));
    this.save(list);
  },
  all(book) { return this.load().filter(x => !book || x.book === book).sort((a, b) => b.t - a.t); },
  count(book) { return this.all(book).length; },
  remove(sig) { this.save(this.load().filter(x => x.sig !== sig)); },
  clear(book) { this.save(this.load().filter(x => x.book !== book)); }
};
