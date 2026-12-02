function googleTranslateElementInit() {
  new google.translate.TranslateElement({
      pageLanguage: 'en', 
      includedLanguages: 'en,fr,ar,es,hi,zh-CN,ta,gu,bn,te,mr,ur,kn,or,ml,pa,as,sa', 
      autoDisplay: false
  }, 'google_translate_element');
}

function setLang(langCode) {
    var domain = window.location.hostname;
    // Clear old conflicting cookies
    document.cookie = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";
    document.cookie = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/; domain=" + domain;
    document.cookie = "googtrans=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/; domain=." + domain;
    
    // Set precise new cookies across paths
    var cookieVal = "googtrans=/en/" + langCode;
    document.cookie = cookieVal + "; path=/;";
    document.cookie = cookieVal + "; path=/; domain=" + domain;
    document.cookie = cookieVal + "; path=/; domain=." + domain;
    
    window.location.reload();
}