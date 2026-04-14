import os
import importlib.util
import json
from typing import Dict, List

class PluginManager:
    def __init__(self, plugins_dir="extensions/"):
        self.plugins_dir = plugins_dir
        self.plugins = {}
        self.loaded_plugins = {}
        
    def discover_plugins(self):
        """Discover available plugins in the plugins directory"""
        if not os.path.exists(self.plugins_dir):
            os.makedirs(self.plugins_dir)
            return []
            
        plugins = []
        for item in os.listdir(self.plugins_dir):
            plugin_path = os.path.join(self.plugins_dir, item)
            if os.path.isdir(plugin_path):
                manifest_path = os.path.join(plugin_path, "manifest.json")
                if os.path.exists(manifest_path):
                    try:
                        with open(manifest_path, 'r') as f:
                            manifest = json.load(f)
                            manifest['path'] = plugin_path
                            plugins.append(manifest)
                    except Exception as e:
                        print(f"Error loading manifest for {item}: {e}")
                        
        self.plugins = {plugin['name']: plugin for plugin in plugins}
        return list(self.plugins.values())
    
    def load_plugin(self, plugin_name):
        """Load a specific plugin"""
        if plugin_name not in self.plugins:
            return {"success": False, "error": "Plugin not found"}
            
        plugin_info = self.plugins[plugin_name]
        plugin_path = plugin_info['path']
        
        # Look for main plugin file
        main_file = plugin_info.get('main', 'main.py')
        main_path = os.path.join(plugin_path, main_file)
        
        if not os.path.exists(main_path):
            return {"success": False, "error": f"Main file {main_file} not found"}
            
        try:
            # Load the plugin module
            spec = importlib.util.spec_from_file_location(plugin_name, main_path)
            if spec is None:
                return {"success": False, "error": f"Could not load spec for {plugin_name}"}
                
            module = importlib.util.module_from_spec(spec)
            if spec.loader is not None:
                spec.loader.exec_module(module)
            else:
                return {"success": False, "error": f"No loader for {plugin_name}"}
            
            # Store loaded plugin
            self.loaded_plugins[plugin_name] = {
                'module': module,
                'info': plugin_info
            }
            
            # Initialize plugin if it has an init function
            if hasattr(module, 'init'):
                module.init()
                
            return {"success": True, "module": module}
        except Exception as e:
            return {"success": False, "error": f"Error loading plugin: {str(e)}"}
    
    def load_all_plugins(self):
        """Load all discovered plugins"""
        results = {}
        for plugin_name in self.plugins:
            results[plugin_name] = self.load_plugin(plugin_name)
        return results
    
    def execute_plugin_function(self, plugin_name, function_name, *args, **kwargs):
        """Execute a specific function in a loaded plugin"""
        if plugin_name not in self.loaded_plugins:
            return {"success": False, "error": "Plugin not loaded"}
            
        plugin = self.loaded_plugins[plugin_name]['module']
        
        if not hasattr(plugin, function_name):
            return {"success": False, "error": f"Function {function_name} not found"}
            
        try:
            func = getattr(plugin, function_name)
            result = func(*args, **kwargs)
            return {"success": True, "result": result}
        except Exception as e:
            return {"success": False, "error": f"Error executing function: {str(e)}"}
    
    def get_plugin_info(self, plugin_name):
        """Get information about a specific plugin"""
        return self.plugins.get(plugin_name, None)
    
    def list_plugins(self):
        """List all discovered plugins"""
        return list(self.plugins.keys())