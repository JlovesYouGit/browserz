// packages/background-sw/src/index.js

// Background service worker for the AI Browser
// This runs in the background and coordinates between different parts of the extension

console.log('AI Browser Background Service Worker started');

// Listen for messages from content scripts or the side panel
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  console.log('Background SW received message:', request);
  
  switch (request.action) {
    case 'contentScriptReady':
      console.log('Content script is ready on tab:', sender.tab.id);
      // Store information about which tabs have our content script loaded
      break;
      
    case 'searchRequest':
      // Handle search requests from the side panel
      handleSearchRequest(request.query, sendResponse);
      return true; // Keep the message channel open for async response
      
    default:
      console.warn('Unknown action:', request.action);
  }
});

async function handleSearchRequest(query, sendResponse) {
  try {
    // In a real implementation, this would call our AI search function
    // For now, we'll simulate a response
    
    // Simulate API call delay
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    const results = {
      query: query,
      snippets: [
        {
          title: "Example Result for: " + query,
          url: "https://example.com/search?q=" + encodeURIComponent(query),
          content: "This is an example search result for your query: " + query,
          relevanceScore: 0.95
        }
      ],
      summary: "This is a simulated summary of the search results for: " + query
    };
    
    sendResponse({ success: true, results });
  } catch (error) {
    console.error('Search error:', error);
    sendResponse({ success: false, error: error.message });
  }
}

// Listen for extension installation
chrome.runtime.onInstalled.addListener((details) => {
  console.log('AI Browser extension installed/updated', details);
  
  // Create context menu items
  chrome.contextMenus.create({
    id: 'ai-browser-search',
    title: 'Search with AI Browser',
    contexts: ['selection']
  });
});

// Listen for context menu clicks
chrome.contextMenus.onClicked.addListener((info, tab) => {
  if (info.menuItemId === 'ai-browser-search') {
    // Send the selected text to the side panel
    chrome.runtime.sendMessage({
      action: 'contextMenuSearch',
      text: info.selectionText,
      tabId: tab.id
    });
  }
});