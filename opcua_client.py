from opcua import Client, ua
from opcua.ua import BrowseDirection
import time

class SubHandler(object):
    def __init__(self, client):
        self.client = client

    def datachange_notification(self, node, val, data):
     try:
        node_id = node.nodeid.to_string()
        print(f"\n=== Data Change Notification ===")
        print(f"Node ID: {node_id}")
        print(f"Raw Value: {val}")
        print(f"Value Type: {type(val)}")
        
        if node_id in self.client.monitored_nodes:
            node_info = self.client.monitored_nodes[node_id]
            display_name = node_info['display_name']
            print(f"Display Name: {display_name}")

            try:
                # Extract value from Variant if necessary
                if isinstance(val, ua.Variant):
                    value = val.Value
                    print(f"Extracted from Variant: {value}, Type: {type(value)}")
                else:
                    value = val
                    print(f"Direct value: {value}, Type: {type(value)}")

                if value is not None:
                    # Convert numeric types to appropriate Python types
                    try:
                        # Try direct integer conversion first
                        converted_val = value
                        print(f"converted_val: {converted_val}")
                    except (ValueError, TypeError):
                        try:
                            # Try float conversion if int fails
                            converted_val = float(value)
                            print(f"Converted to float: {converted_val}")
                        except (ValueError, TypeError):
                            if isinstance(value, bool):
                                converted_val = bool(value)
                                print(f"Converted to bool: {converted_val}")
                            elif isinstance(value, str):
                                converted_val = str(value)
                                print(f"Converted to string: {converted_val}")
                            elif isinstance(value, (list, tuple)):
                                converted_val = list(value)
                                print(f"Converted to list: {converted_val}")
                            else:
                                # If all else fails, use string representation
                                converted_val = str(value)
                                print(f"Fallback to string: {converted_val}")

                    # Store the converted value
                    self.client.subscribed_data[display_name] = converted_val
                    print(f"[UPDATE] Successfully updated {display_name}: {converted_val} (type: {type(converted_val)})")
                else:
                    self.client.subscribed_data[display_name] = None
                    print(f"Received null value for {display_name}")

            except Exception as e:
                print(f"\nError Converting Value:")
                print(f"Error Type: {type(e)}")
                print(f"Error Message: {str(e)}")
                print(f"Value that caused error: {val}")
                self.client.subscribed_data[display_name] = None
        else:
            print(f"Node {node_id} not found in monitored nodes")

     except Exception as e:
        print(f"Error in data change notification: {e}")

    def event_notification(self, event):
        print("Python: New event", event)

class OPCUA_Client:
    def __init__(self, server_url, app):
        """Initialize OPC UA Client"""
        self.client = Client(server_url)
        self.app = app
        self.subscribed_data = {}
        self.subscription = None
        self.monitored_nodes = {}
        self.tree_structure = {}
        self.handler = SubHandler(self)

        try:
            self.client.connect()
            print("[SUCCESS] Connected to OPC UA Server")
        except Exception as e:
            print(f"[ERROR] Connection Failed: {e}")
            self.client = None

    def browse_children(self, node_id_str):
        """Browse child nodes and return their names and IDs"""
        try:
            node = self.client.get_node(node_id_str)
            children = node.get_children()
            result = []
            
            for child in children:
                try:
                    # Get node attributes safely
                    try:
                        name = child.get_display_name().Text
                        if not name:
                            raise ValueError("Empty DisplayName")
                    except:
                        try:
                            name = child.get_browse_name().Name
                        except:
                            name = "Unnamed Node"
                    
                    node_id = child.nodeid.to_string()
                    
                    try:
                        node_class = child.get_node_class()
                    except:
                        node_class = ua.NodeClass.Unspecified
                    
                    # Add icons based on node class
                    if node_class == ua.NodeClass.Object:
                        name = "📁 " + name
                    elif node_class == ua.NodeClass.Variable:
                        name = "📊 " + name
                    elif node_class == ua.NodeClass.Method:
                        name = "⚡ " + name
                    else:
                        name = "📄 " + name
                    
                    result.append((name, node_id, node_class))
                except Exception as e:
                    print(f"Error getting child node info: {e}")
                    continue
            
            return sorted(result, key=lambda x: x[0])
        except Exception as e:
            print(f"Browse error: {e}")
            return []

    def get_node_name(self, node):
        """Safely get node name using multiple methods"""
        try:
            # Try different methods to get the node name
            try:
                return node.get_browse_name().Name
            except:
                pass
            
            try:
                return node.get_display_name().Text
            except:
                pass
            
            try:
                return node.nodeid.Identifier
            except:
                pass
            
            return "Unnamed Node"
        except Exception as e:
            print(f"Error getting node name: {e}")
            return "Unnamed Node"

    def subscribe_to_nodes(self, node_map):
        """Subscribe to nodes for monitoring"""
        print("📥 Subscribing to nodes:", node_map)
        try:
            # Create subscription if it doesn't exist
            if not self.subscription:
                self.subscription = self.client.create_subscription(500, self.handler)
            
            # Subscribe to each node
            for display_name, node_id in node_map.items():
                try:
                    node = self.client.get_node(node_id)
                    if node:
                        # Get node class
                        try:
                            node_class = node.get_node_class()
                        except:
                            node_class = ua.NodeClass.Unspecified
                        
                        # Subscribe to data changes for Variable nodes
                        if node_class == ua.NodeClass.Variable:
                            handle = self.subscription.subscribe_data_change(node)
                            if handle:
                                # Store node information
                                self.monitored_nodes[node_id] = {
                                    'display_name': display_name,
                                    'handle': handle,
                                    'node_class': node_class
                                }
                                # Initialize value
                                self.subscribed_data[display_name] = None
                                print(f"[SUCCESS] Subscribed to variable: {display_name}")
                        else:
                            print(f"Skipping non-variable node: {display_name}")

                except Exception as e:
                    print(f"Error subscribing to {display_name}: {e}")
                    continue

            return True
        except Exception as e:
            print(f"[ERROR] Subscription Error: {e}")
            return False

    def get_subscribed_data(self):
        """Get the latest subscribed data"""
        return self.subscribed_data.copy()

    def unsubscribe_node(self, node_id):
        """Unsubscribe from a specific node"""
        try:
            if node_id in self.monitored_nodes:
                node_info = self.monitored_nodes[node_id]
                display_name = node_info['display_name']
                
                # Remove from subscribed data
                if display_name in self.subscribed_data:
                    del self.subscribed_data[display_name]
                
                # Remove from monitored nodes
                del self.monitored_nodes[node_id]
                
                print(f"[SUCCESS] Unsubscribed from node: {display_name}")
        except Exception as e:
            print(f"[ERROR] Error unsubscribing from node: {e}")

    def unsubscribe_all(self):
        """Unsubscribe from all nodes"""
        try:
            if self.subscription:
                self.subscription.delete()
                self.subscription = None
            self.monitored_nodes.clear()
            self.subscribed_data.clear()
            print("[SUCCESS] Unsubscribed from all nodes")
        except Exception as e:
            print(f"[ERROR] Error unsubscribing from all nodes: {e}")

    def get_scada_data(self):
     """Get current values of all subscribed nodes"""
     try:
        if not self.client or not self.monitored_nodes:
            return {}
        
        current_data = {}
        for node_id, node_info in self.monitored_nodes.items():
            try:
                node = self.client.get_node(node_id)
                if node:
                    try:
                        value = node.get_value()
                        if value is not None:
                            # Convert value based on data type
                            if isinstance(value, (int, ua.Int16, ua.Int32, ua.Int64,
                                ua.UInt16, ua.UInt32, ua.UInt64)):
                                value = int(value)
                            elif isinstance(value, (float, ua.Float, ua.Double)):
                                value = float(value)
                            elif isinstance(value, bool):
                                value = bool(value)
                            elif isinstance(value, str):
                                value = str(value)
                            elif isinstance(value, (list, tuple)):
                                value = list(value)
                            else:
                                # Handle any other numeric types
                                try:
                                    value = int(value)
                                except:
                                    try:
                                        value = float(value)
                                    except:
                                        value = str(value)
                            
                            # Store the value with the display name
                            display_name = node_info['display_name']
                            current_data[display_name] = value
                            print(f"[READ] Read value for {display_name}: {value}")
                        else:
                            current_data[node_info['display_name']] = None
                            print(f"No value available for {node_info['display_name']}")
                    except Exception as e:
                        print(f"Error reading value for {node_info['display_name']}: {e}")
                        current_data[node_info['display_name']] = None
                else:
                    print(f"Node not found: {node_info['display_name']}")
                    current_data[node_info['display_name']] = None
            except Exception as e:
                print(f"Error processing node {node_id}: {e}")
                continue
        
        return current_data
     except Exception as e:
        print(f"Error getting SCADA data: {e}")
        return {}

    def get_node_info(self, node_id):
        """Get detailed information about a node"""
        try:
            node = self.client.get_node(node_id)
            info = {
                "name": self.get_node_name(node),
                "node_id": node_id
            }
            
            # Get node class safely
            try:
                info["node_class"] = node.get_node_class()
            except:
                info["node_class"] = ua.NodeClass.Unspecified
            
            # Add class-specific information
            if info["node_class"] == ua.NodeClass.Variable:
                try:
                    info["data_type"] = node.get_data_type().browse_name.Name
                    info["value"] = node.get_value()
                    info["access_level"] = node.get_access_level()
                    info["user_access_level"] = node.get_user_access_level()
                except Exception as e:
                    print(f"Error getting variable details: {e}")
            
            elif info["node_class"] == ua.NodeClass.Object:
                try:
                    info["object_type"] = node.get_type_definition().browse_name.Name
                except Exception as e:
                    print(f"Error getting object details: {e}")
            
            return info
        except Exception as e:
            print(f"Error getting node info: {e}")
            return None

    def disconnect(self):
        """Clean disconnect from the server"""
        try:
            self.unsubscribe_all()
            if self.client:
                self.client.disconnect()
                self.client = None
            self.tree_structure.clear()
            print("[DISCONNECT] OPC UA Client disconnected successfully")
        except Exception as e:
            print(f"[ERROR] Error during disconnection: {e}")
