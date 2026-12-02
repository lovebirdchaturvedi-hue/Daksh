
  document.addEventListener("tidioChat-ready", function() {
    if (window.tidioChatApi && typeof window.tidioChatApi.close === 'function') {
      window.tidioChatApi.close();
    }
  });
