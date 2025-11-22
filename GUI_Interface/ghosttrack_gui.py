#!/usr/bin/python
# << CODE BY HUNX04 - MODIFIED FOR GUI BY QWEN
# << Modified GhostTrack to have a user-friendly GUI interface
# << Original functionality preserved with modern UI

import json
import requests
import phonenumbers
from phonenumbers import carrier, geocoder, timezone
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time

class GhostTrackGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("GhostTrack - User Friendly Interface")
        self.root.geometry("800x600")
        self.root.configure(bg='#2c3e50')
        
        # Set window icon if available
        try:
            self.root.iconbitmap('ghosttrack_icon.ico')  # Optional icon
        except:
            pass  # Ignore if icon is not available
        
        # Create main frame
        main_frame = tk.Frame(root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(main_frame, text="GHOST TRACK", font=("Arial", 24, "bold"), fg='#ecf0f1', bg='#2c3e50')
        title_label.pack(pady=(0, 20))
        
        subtitle_label = tk.Label(main_frame, text="Advanced Information Gathering Tool", 
                                 font=("Arial", 12), fg='#bdc3c7', bg='#2c3e50')
        subtitle_label.pack(pady=(0, 30))
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs
        self.create_ip_tracker_tab()
        self.create_show_ip_tab()
        self.create_phone_tracker_tab()
        self.create_username_tracker_tab()
        self.create_about_tab()
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = tk.Label(root, textvariable=self.status_var, bd=1, relief=tk.SUNKEN, anchor=tk.W, bg='#34495e', fg='#ecf0f1')
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def create_ip_tracker_tab(self):
        ip_frame = tk.Frame(self.notebook, bg='#34495e')
        self.notebook.add(ip_frame, text="IP Tracker")
        
        # IP Input
        ip_input_frame = tk.Frame(ip_frame, bg='#34495e')
        ip_input_frame.pack(pady=20, padx=20, fill=tk.X)
        
        tk.Label(ip_input_frame, text="Enter IP Address:", font=("Arial", 12), fg='#ecf0f1', bg='#34495e').pack(anchor=tk.W)
        
        self.ip_entry = tk.Entry(ip_input_frame, font=("Arial", 12), width=30)
        self.ip_entry.pack(pady=5, fill=tk.X)
        self.ip_entry.bind("<Return>", lambda event: self.track_ip())
        
        # Track button
        track_button = tk.Button(ip_input_frame, text="Track IP", command=self.track_ip, 
                                bg='#3498db', fg='white', font=("Arial", 12), relief=tk.FLAT)
        track_button.pack(pady=10)
        
        # Result display
        result_frame = tk.LabelFrame(ip_frame, text="IP Information", bg='#34495e', fg='#ecf0f1', font=("Arial", 12))
        result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.ip_result_text = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD, bg='#ecf0f1', fg='#2c3e50', 
                                                        font=("Arial", 10), state=tk.DISABLED)
        self.ip_result_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
    
    def create_show_ip_tab(self):
        show_ip_frame = tk.Frame(self.notebook, bg='#34495e')
        self.notebook.add(show_ip_frame, text="Show My IP")
        
        # Show My IP button
        show_ip_button = tk.Button(show_ip_frame, text="Show My IP Address", command=self.show_my_ip,
                                  bg='#2ecc71', fg='white', font=("Arial", 14), width=20, height=2, relief=tk.FLAT)
        show_ip_button.pack(pady=50)
        
        # Result display
        result_frame = tk.LabelFrame(show_ip_frame, text="Your IP Information", bg='#34495e', fg='#ecf0f1', font=("Arial", 12))
        result_frame.pack(pady=10, padx=20, fill=tk.X)
        
        self.show_ip_result_text = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD, height=5, bg='#ecf0f1', fg='#2c3e50', 
                                                             font=("Arial", 10), state=tk.DISABLED)
        self.show_ip_result_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
    
    def create_phone_tracker_tab(self):
        phone_frame = tk.Frame(self.notebook, bg='#34495e')
        self.notebook.add(phone_frame, text="Phone Tracker")
        
        # Phone Input
        phone_input_frame = tk.Frame(phone_frame, bg='#34495e')
        phone_input_frame.pack(pady=20, padx=20, fill=tk.X)
        
        tk.Label(phone_input_frame, text="Enter Phone Number (Ex: +6281xxxxxxxxx):", font=("Arial", 12), 
                 fg='#ecf0f1', bg='#34495e').pack(anchor=tk.W)
        
        self.phone_entry = tk.Entry(phone_input_frame, font=("Arial", 12), width=30)
        self.phone_entry.pack(pady=5, fill=tk.X)
        self.phone_entry.bind("<Return>", lambda event: self.track_phone())
        
        # Track button
        track_button = tk.Button(phone_input_frame, text="Track Phone Number", command=self.track_phone,
                                bg='#e67e22', fg='white', font=("Arial", 12), relief=tk.FLAT)
        track_button.pack(pady=10)
        
        # Result display
        result_frame = tk.LabelFrame(phone_frame, text="Phone Information", bg='#34495e', fg='#ecf0f1', font=("Arial", 12))
        result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.phone_result_text = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD, bg='#ecf0f1', fg='#2c3e50', 
                                                          font=("Arial", 10), state=tk.DISABLED)
        self.phone_result_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
    
    def create_username_tracker_tab(self):
        username_frame = tk.Frame(self.notebook, bg='#34495e')
        self.notebook.add(username_frame, text="Username Tracker")
        
        # Username Input
        username_input_frame = tk.Frame(username_frame, bg='#34495e')
        username_input_frame.pack(pady=20, padx=20, fill=tk.X)
        
        tk.Label(username_input_frame, text="Enter Username:", font=("Arial", 12), fg='#ecf0f1', bg='#34495e').pack(anchor=tk.W)
        
        self.username_entry = tk.Entry(username_input_frame, font=("Arial", 12), width=30)
        self.username_entry.pack(pady=5, fill=tk.X)
        self.username_entry.bind("<Return>", lambda event: self.track_username())
        
        # Track button
        track_button = tk.Button(username_input_frame, text="Track Username", command=self.track_username,
                                bg='#9b59b6', fg='white', font=("Arial", 12), relief=tk.FLAT)
        track_button.pack(pady=10)
        
        # Result display
        result_frame = tk.LabelFrame(username_frame, text="Social Media Results", bg='#34495e', fg='#ecf0f1', font=("Arial", 12))
        result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.username_result_text = scrolledtext.ScrolledText(result_frame, wrap=tk.WORD, bg='#ecf0f1', fg='#2c3e50', 
                                                             font=("Arial", 10), state=tk.DISABLED)
        self.username_result_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
    
    def create_about_tab(self):
        about_frame = tk.Frame(self.notebook, bg='#34495e')
        self.notebook.add(about_frame, text="About")
        
        about_text = """
GhostTrack - User Friendly Interface

Version: 2.2 (GUI Enhanced)
Author: HunxByts (Original) + Qwen (GUI Enhancement)

Description:
GhostTrack is a powerful OSINT (Open Source Intelligence) tool that helps gather information about:
- IP Addresses (location, ISP, timezone, etc.)
- Phone Numbers (carrier, location, timezone, etc.)
- Usernames (across multiple social platforms)

Features:
- Modern GUI interface
- Easy to use
- Real-time information gathering
- Multiple tracking options

How to use:
1. Select the tab for the type of tracking you want
2. Enter the required information (IP, phone number, or username)
3. Click the track button
4. View the results in the output area

Disclaimer:
This tool is for educational purposes only. Use responsibly and in accordance with local laws.
        """
        
        text_widget = scrolledtext.ScrolledText(about_frame, wrap=tk.WORD, bg='#ecf0f1', fg='#2c3e50', 
                                               font=("Arial", 10))
        text_widget.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        text_widget.insert(tk.END, about_text)
        text_widget.config(state=tk.DISABLED)
    
    def update_status(self, message):
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def display_text(self, text_widget, text):
        text_widget.config(state=tk.NORMAL)
        text_widget.delete(1.0, tk.END)
        text_widget.insert(tk.END, text)
        text_widget.config(state=tk.DISABLED)
    
    def track_ip(self):
        ip = self.ip_entry.get().strip()
        if not ip:
            messagebox.showwarning("Input Error", "Please enter an IP address")
            return
        
        # Show loading
        self.display_text(self.ip_result_text, "Tracking IP... Please wait...")
        self.update_status("Tracking IP address...")
        
        # Run in a separate thread to prevent GUI freezing
        threading.Thread(target=self._track_ip_worker, args=(ip,)).start()
    
    def _track_ip_worker(self, ip):
        try:
            req_api = requests.get(f"http://ipwho.is/{ip}")  # API IPWHOIS.IS
            ip_data = json.loads(req_api.text)
            
            if req_api.status_code != 200:
                self.display_text(self.ip_result_text, f"Error: {ip_data.get('error', {}).get('info', 'Unknown error')}")
                self.update_status("Error occurred while tracking IP")
                return
            
            # Format the output
            result = f"""
IP Target        : {ip}
Type IP          : {ip_data["type"]}
Country          : {ip_data["country"]}
Country Code     : {ip_data["country_code"]}
City             : {ip_data["city"]}
Continent        : {ip_data["continent"]}
Continent Code   : {ip_data["continent_code"]}
Region           : {ip_data["region"]}
Region Code      : {ip_data["region_code"]}
Latitude         : {ip_data["latitude"]}
Longitude        : {ip_data["longitude"]}
Maps             : https://www.google.com/maps/@{int(ip_data['latitude'])},{int(ip_data['longitude'])},8z
EU               : {ip_data["is_eu"]}
Postal           : {ip_data["postal"]}
Calling Code     : {ip_data["calling_code"]}
Capital          : {ip_data["capital"]}
Borders          : {ip_data["borders"]}
Country Flag     : {ip_data["flag"]["emoji"]}
ASN              : {ip_data["connection"]["asn"]}
ORG              : {ip_data["connection"]["org"]}
ISP              : {ip_data["connection"]["isp"]}
Domain           : {ip_data["connection"]["domain"]}
Timezone ID      : {ip_data["timezone"]["id"]}
Timezone ABBR    : {ip_data["timezone"]["abbr"]}
Timezone DST     : {ip_data["timezone"]["is_dst"]}
Timezone Offset  : {ip_data["timezone"]["offset"]}
Timezone UTC     : {ip_data["timezone"]["utc"]}
Current Time     : {ip_data["timezone"]["current_time"]}
            """.strip()
            
            self.display_text(self.ip_result_text, result)
            self.update_status("IP tracking completed successfully")
        
        except Exception as e:
            self.display_text(self.ip_result_text, f"Error: {str(e)}")
            self.update_status("Error occurred while tracking IP")
    
    def show_my_ip(self):
        # Show loading
        self.display_text(self.show_ip_result_text, "Getting your IP address... Please wait...")
        self.update_status("Getting your IP address...")
        
        # Run in a separate thread
        threading.Thread(target=self._show_my_ip_worker).start()
    
    def _show_my_ip_worker(self):
        try:
            response = requests.get('https://api.ipify.org/')
            my_ip = response.text
            
            result = f"""
Your Public IP Address: {my_ip}

Additional Information:
- This is your public IP address as seen by external services
- It may differ from your local network IP (e.g., 192.168.x.x)
- Your ISP assigns this address to your internet connection
            """.strip()
            
            self.display_text(self.show_ip_result_text, result)
            self.update_status("Retrieved your IP address successfully")
        
        except Exception as e:
            self.display_text(self.show_ip_result_text, f"Error: {str(e)}")
            self.update_status("Error occurred while getting your IP")
    
    def track_phone(self):
        phone_number = self.phone_entry.get().strip()
        if not phone_number:
            messagebox.showwarning("Input Error", "Please enter a phone number")
            return
        
        # Show loading
        self.display_text(self.phone_result_text, "Tracking phone number... Please wait...")
        self.update_status("Tracking phone number...")
        
        # Run in a separate thread
        threading.Thread(target=self._track_phone_worker, args=(phone_number,)).start()
    
    def _track_phone_worker(self, phone_number):
        try:
            default_region = "US"  # Changed to US as default instead of ID
            parsed_number = phonenumbers.parse(phone_number, default_region)  # VARIABLE PHONENUMBERS
            region_code = phonenumbers.region_code_for_number(parsed_number)
            jenis_provider = carrier.name_for_number(parsed_number, "en")
            location = geocoder.description_for_number(parsed_number, "en")
            is_valid_number = phonenumbers.is_valid_number(parsed_number)
            is_possible_number = phonenumbers.is_possible_number(parsed_number)
            formatted_number = phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.INTERNATIONAL)
            formatted_number_for_mobile = phonenumbers.format_number_for_mobile_dialing(parsed_number, default_region,
                                                                                        with_formatting=True)
            number_type = phonenumbers.number_type(parsed_number)
            timezone1 = timezone.time_zones_for_number(parsed_number)
            timezoneF = ', '.join(timezone1)

            # Format the output
            result = f"""
Phone Number Information:
Location             : {location}
Region Code          : {region_code}
Timezone             : {timezoneF}
Operator             : {jenis_provider}
Valid number         : {is_valid_number}
Possible number      : {is_possible_number}
International format : {formatted_number}
Mobile format        : {formatted_number_for_mobile}
Original number      : {parsed_number.national_number}
E.164 format         : {phonenumbers.format_number(parsed_number, phonenumbers.PhoneNumberFormat.E164)}
Country code         : {parsed_number.country_code}
Local number         : {parsed_number.national_number}
            """.strip()
            
            if number_type == phonenumbers.PhoneNumberType.MOBILE:
                result += "\nType                 : This is a mobile number"
            elif number_type == phonenumbers.PhoneNumberType.FIXED_LINE:
                result += "\nType                 : This is a fixed-line number"
            else:
                result += "\nType                 : This is another type of number"
            
            self.display_text(self.phone_result_text, result)
            self.update_status("Phone number tracking completed successfully")
        
        except Exception as e:
            self.display_text(self.phone_result_text, f"Error: {str(e)}")
            self.update_status("Error occurred while tracking phone number")
    
    def track_username(self):
        username = self.username_entry.get().strip()
        if not username:
            messagebox.showwarning("Input Error", "Please enter a username")
            return
        
        # Show loading
        self.display_text(self.username_result_text, "Tracking username... Please wait...")
        self.update_status("Tracking username across social platforms...")
        
        # Run in a separate thread
        threading.Thread(target=self._track_username_worker, args=(username,)).start()
    
    def _track_username_worker(self, username):
        try:
            results = {}
            social_media = [
                {"url": "https://www.facebook.com/{}", "name": "Facebook"},
                {"url": "https://www.twitter.com/{}", "name": "Twitter"},
                {"url": "https://www.instagram.com/{}", "name": "Instagram"},
                {"url": "https://www.linkedin.com/in/{}", "name": "LinkedIn"},
                {"url": "https://www.github.com/{}", "name": "GitHub"},
                {"url": "https://www.pinterest.com/{}", "name": "Pinterest"},
                {"url": "https://www.tumblr.com/{}", "name": "Tumblr"},
                {"url": "https://www.youtube.com/{}", "name": "YouTube"},
                {"url": "https://soundcloud.com/{}", "name": "SoundCloud"},
                {"url": "https://www.snapchat.com/add/{}", "name": "Snapchat"},
                {"url": "https://www.tiktok.com/@{}", "name": "TikTok"},
                {"url": "https://www.behance.net/{}", "name": "Behance"},
                {"url": "https://www.medium.com/@{}", "name": "Medium"},
                {"url": "https://www.quora.com/profile/{}", "name": "Quora"},
                {"url": "https://www.flickr.com/people/{}", "name": "Flickr"},
                {"url": "https://www.periscope.tv/{}", "name": "Periscope"},
                {"url": "https://www.twitch.tv/{}", "name": "Twitch"},
                {"url": "https://www.dribbble.com/{}", "name": "Dribbble"},
                {"url": "https://www.stumbleupon.com/stumbler/{}", "name": "StumbleUpon"},
                {"url": "https://www.ello.co/{}", "name": "Ello"},
                {"url": "https://www.producthunt.com/@{}", "name": "Product Hunt"},
                {"url": "https://telegram.me/{}", "name": "Telegram"},
                {"url": "https://www.weheartit.com/{}", "name": "We Heart It"}
            ]
            
            for i, site in enumerate(social_media):
                url = site['url'].format(username)
                try:
                    response = requests.get(url, timeout=10)  # Added timeout to prevent hanging
                    if response.status_code == 200:
                        results[site['name']] = url
                    else:
                        results[site['name']] = "❌ Not found"
                except:
                    results[site['name']] = "❌ Error checking"
                
                # Update status as we check each site
                self.update_status(f"Checking {site['name']}... ({i+1}/{len(social_media)})")
            
            # Format the output
            result = f"Username: {username}\n\n"
            result += "Social Media Results:\n"
            result += "="*50 + "\n"
            
            found_count = 0
            for site, url in results.items():
                if url.startswith("http"):
                    result += f"✅ {site}: {url}\n"
                    found_count += 1
                else:
                    result += f"{url} {site}\n"
            
            result += f"\nFound on {found_count} platforms out of {len(social_media)}"
            
            self.display_text(self.username_result_text, result)
            self.update_status(f"Username tracking completed. Found on {found_count} platforms.")
        
        except Exception as e:
            self.display_text(self.username_result_text, f"Error: {str(e)}")
            self.update_status("Error occurred while tracking username")


def main():
    root = tk.Tk()
    app = GhostTrackGUI(root)
    root.mainloop()

if __name__ == '__main__':
    main()