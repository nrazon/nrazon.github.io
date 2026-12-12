/* JSON işlerini ayrı iş parçacığında yürütür; arayüz büyük dosyalarda donmaz. Ağ isteği yok. */
importScripts("/devtools/assets/json-engine.js?v=1");
self.onmessage = function (e) {
  var d = e.data;
  try {
    var r = self.JsonEngine.run(d.op, d.text, d.opts);
    r.id = d.id;
    self.postMessage(r);
  } catch (err) {
    self.postMessage({ id: d.id, ok: false, fatal: String(err && err.message || err) });
  }
};
