// packages/content-script/src/index.js

// This script runs in the context of web pages
// It can access and manipulate the DOM

console.log('AI Browser Content Script loaded');

// Listen for messages from the background script or side panel
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  console.log('Content script received message:', request);
  
  switch (request.action) {
    case 'getPageContent':
      // Extract page content
      const content = {
        title: document.title,
        url: window.location.href,
        text: document.body.innerText,
        html: document.body.innerHTML
      };
      sendResponse({ content });
      break;
      
    case 'highlightText':
      // Highlight specific text on the page
      highlightText(request.text);
      sendResponse({ success: true });
      break;
      
    default:
      sendResponse({ error: 'Unknown action' });
  }
  
  // Return true to indicate we'll send a response asynchronously
  return true;
});

function highlightText(text) {
  // Simple text highlighting implementation
  const elements = document.querySelectorAll('p, div, span, h1, h2, h3, h4, h5, h6');
  elements.forEach(element => {
    const innerHTML = element.innerHTML;
    const highlightedHTML = innerHTML.replace(
      new RegExp(`(${text})`, 'gi'),
      '<span style="background-color: yellow; font-weight: bold;">$1</span>'
    );
    element.innerHTML = highlightedHTML;
  });
}

// Notify the background script that the content script is ready
chrome.runtime.sendMessage({ action: 'contentScriptReady' });