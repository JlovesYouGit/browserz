const { app, BrowserWindow, ipcMain } = require('electron');
const path = require('path');
const { spawn } = require('child_process');

// Keep a global reference of the window object, if you don't, the window will
// be closed automatically when the JavaScript object is garbage collected.
let mainWindow;
let apiProcess;

function createWindow () {
  // Create the browser window.
  mainWindow = new BrowserWindow({
    width: 1200,
    height: 800,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      preload: path.join(__dirname, 'preload.js')
    },
    icon: path.join(__dirname, 'assets', 'icon.ico')
  });

  // Load the frontend HTML file
  mainWindow.loadFile('frontend.html');

  // Open the DevTools in development
  // mainWindow.webContents.openDevTools();

  // Emitted when the window is closed.
  mainWindow.on('closed', function () {
    // Dereference the window object, usually you would store windows
    // in an array if your app supports multi windows, this is the time
    // when you should delete the corresponding element.
    mainWindow = null;
  });
}

// Start the Python API server
function startAPIServer() {
  const pythonPath = path.join(__dirname, 'browser_env', 'Scripts', 'python.exe');
  const apiScript = path.join(__dirname, 'api.py');
  
  apiProcess = spawn(pythonPath, [apiScript], {
    cwd: __dirname
  });

  apiProcess.stdout.on('data', (data) => {
    console.log(`API Server: ${data}`);
  });

  apiProcess.stderr.on('data', (data) => {
    console.error(`API Server Error: ${data}`);
  });

  apiProcess.on('close', (code) => {
    console.log(`API Server process exited with code ${code}`);
  });
}

// This method will be called when Electron has finished
// initialization and is ready to create browser windows.
// Some APIs can only be used after this event occurs.
app.whenReady().then(() => {
  // Start the API server
  startAPIServer();
  
  // Create the main window
  createWindow();

  app.on('activate', function () {
    // On macOS it's common to re-create a window in the app when the
    // dock icon is clicked and there are no other windows open.
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
});

// Quit when all windows are closed, except on macOS. There, it's common
// for applications and their menu bar to stay active until the user quits
// explicitly with Cmd + Q.
app.on('window-all-closed', function () {
  if (process.platform !== 'darwin') {
    // Kill the API server process
    if (apiProcess) {
      apiProcess.kill();
    }
    app.quit();
  }
});

// In this file you can include the rest of your app's specific main process
// code. You can also put them in separate files and require them here.