"""Build the standalone web page (index.html) from src/app.html.

src/app.html is the same page that runs as a Claude artifact. There it syncs
through Claude's shared db. Here we put a small stand-in for that db in front
of it, backed by Cloud Firestore, so the page runs on any static host.

Usage: python3 tools/make_web.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIREBASE_SDK = "13.4.0"
FIREBASE_CONFIG = {
    "apiKey": "AIzaSyALHbPqWzAM17iQouWmoGveq5dANjN7akQ",
    "authDomain": "espanol100-dh.firebaseapp.com",
    "projectId": "espanol100-dh",
    "storageBucket": "espanol100-dh.firebasestorage.app",
    "messagingSenderId": "822874380554",
    "appId": "1:822874380554:web:8762fa7e36e26b02b702f3",
}

HEAD = """<meta name="theme-color" content="#c8102e">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Español 100">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
"""

# Same surface the app uses from Claude's db: doc(path).onSnapshot / .set
SHIM = """<script>
(function(){
  var SDK='https://www.gstatic.com/firebasejs/%(sdk)s/';
  var CFG=%(cfg)s;
  var dbp=null;
  function load(){
    if(dbp)return dbp;
    dbp=Promise.all([import(SDK+'firebase-app.js'),import(SDK+'firebase-firestore.js')]).then(function(m){
      var app=m[0].initializeApp(CFG),F=m[1],fs=F.getFirestore(app);
      function wrap(s){return{exists:s.exists(),data:function(){return s.data()},metadata:{fromCache:s.metadata.fromCache}}}
      return Object.freeze({doc:function(path){var r=F.doc(fs,path);return{
        onSnapshot:function(next,err){return F.onSnapshot(r,function(s){next(wrap(s))},function(e){if(err)err(e)})},
        set:function(v){return F.setDoc(r,v).catch(function(e){if(e&&e.code==='permission-denied')e.code='invalid_argument';throw e})}
      }}});
    }).catch(function(){return null});
    return dbp;
  }
  window.claude={use:function(name){return name==='db'?load():Promise.resolve(null)}};
})();
</script>
"""


def main():
    src = (ROOT / "src" / "app.html").read_text(encoding="utf-8")

    def rep(old, new):
        nonlocal src
        assert src.count(old) == 1, old[:60]
        src = src.replace(old, new)

    rep('<meta name="viewport" content="width=device-width,initial-scale=1">',
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n' + HEAD.strip())
    rep("<script>", SHIM % {"sdk": FIREBASE_SDK, "cfg": json.dumps(FIREBASE_CONFIG)} + "<script>")
    rep("local:'이 기기에만 저장돼요. Claude에 로그인해서 열면 폰끼리 동기화돼요.'",
        "local:'이 기기에만 저장돼요. 인터넷에 연결되면 폰끼리 동기화돼요.'")
    rep("readonly:'보기 권한이라 기록이 저장되지 않아요. 소유자에게 편집 권한을 받아 주세요.'",
        "readonly:'서버가 기록을 받지 않았어요. 이 기기에는 저장되고 있어요.'")
    (ROOT / "index.html").write_text(src, encoding="utf-8")
    print("wrote", ROOT / "index.html")


if __name__ == "__main__":
    main()
