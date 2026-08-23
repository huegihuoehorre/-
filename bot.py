import telebot
from telebot import types, apihelper
import requests
import re
import string
import time
import random
import threading
import json
import io
from typing import Dict, Optional, List

TOKEN = "8918677663:AAE4RhtE_vtbrJPymluvMlzcQJEprDAapNE"
apihelper.RETRY_ON_ERROR = True
bot = telebot.TeleBot(TOKEN)

CREDITS = """
Report - Advanced Reporting Tool
Developed by IG : rnm79_ | DM :@
channel : @MBTZEN
"""

REPORT_TYPES = {
    "1": {"name": "Suicide or Self Injury", "tags": ["ig_report_account", "ig_its_inappropriate", "suicide_or_self_harm_or_eating_disorder_concern"], "selected_tag_types": '["suicide_or_self_harm_concern-suicide_or_self_injury"]', "jazoest": "22738"},
    "2": {"name": "Spam", "tags": ["ig_report_account", "ig_its_inappropriate"], "selected_tag_types": '["ig_spam_v3"]', "jazoest": "22738"},
    "3": {"name": "I Don't Like It", "tags": ["ig_report_account", "ig_its_inappropriate"], "selected_tag_types": '["ig_i_dont_like_it_v3"]', "jazoest": "22738"},
    "4": {"name": "Threat to Share Nude Images (U18) - Path 1", "tags": ["ig_report_account", "ig_its_inappropriate", "bullying_or_unwanted_contact", "adult_content-threatening_to_share_nude_images"], "selected_tag_types": '["adult_content-threat_to_share_nude_images-u18-yes"]', "jazoest": "22738"},
    "5": {"name": "Harassment or Abuse (Me, U18)", "tags": ["ig_report_account", "ig_its_inappropriate", "bullying_or_unwanted_contact", "harrassment_or_abuse-harassment", "harrassment_or_abuse-harassment-me"], "selected_tag_types": '["harrassment_or_abuse-harassment-me-u18-yes"]', "jazoest": "22738"},
    "6": {"name": "Annoying or Spam (Misleading)", "tags": ["ig_report_account", "ig_its_inappropriate", "bullying_or_unwanted_contact"], "selected_tag_types": '["misleading_annoying_or_scam-annoying_or_spam"]', "jazoest": "22738"},
    "7": {"name": "Eating Disorder", "tags": ["ig_report_account", "ig_its_inappropriate", "suicide_or_self_harm_or_eating_disorder_concern"], "selected_tag_types": '["suicide_or_self_harm_concern-eating_disorder"]', "jazoest": "22738"},
    "8": {"name": "Credible Threat (Violence)", "tags": ["ig_report_account", "ig_its_inappropriate", "violence_hate_or_exploitation"], "selected_tag_types": '["violent_hateful_or_disturbing-credible_threat"]', "jazoest": "22738"},
    "9": {"name": "Terrorism or Organized Crime", "tags": ["ig_report_account", "ig_its_inappropriate", "violence_hate_or_exploitation"], "selected_tag_types": '["violent_hateful_or_disturbing-terrorism_or_organized_crime"]', "jazoest": "22738"},
    "10": {"name": "Human Trafficking", "tags": ["ig_report_account", "ig_its_inappropriate", "violence_hate_or_exploitation", "violence_hate_or_exploitation-exploitation"], "selected_tag_types": '["human_trafficking"]', "jazoest": "22738"},
    "11": {"name": "Sexual Exploitation (Under 18) - Path 1", "tags": ["ig_report_account", "ig_its_inappropriate", "violence_hate_or_exploitation", "violence_hate_or_exploitation-exploitation", "adult_content-sexual_exploitation"], "selected_tag_types": '["violence_hate_or_exploitation-sexual_exploitation-yes"]', "jazoest": "22738"},
    "12": {"name": "Hate Speech or Symbols", "tags": ["ig_report_account", "ig_its_inappropriate", "violence_hate_or_exploitation"], "selected_tag_types": '["violent_hateful_or_disturbing-promotes_hate-hate_speech_or_symbols"]', "jazoest": "22738"},
    "13": {"name": "Violence", "tags": ["ig_report_account", "ig_its_inappropriate", "violence_hate_or_exploitation"], "selected_tag_types": '["violent_hateful_or_disturbing-violence"]', "jazoest": "22738"},
    "14": {"name": "Animal Abuse", "tags": ["ig_report_account", "ig_its_inappropriate", "violence_hate_or_exploitation"], "selected_tag_types": '["violent_hateful_or_disturbing-animal_abuse"]', "jazoest": "22738"},
    "15": {"name": "Violence - Death or Severe Injury", "tags": ["ig_report_account", "ig_its_inappropriate", "violence_hate_or_exploitation"], "selected_tag_types": '["violent_hateful_or_disturbing-violence_death_or_severe_injury"]', "jazoest": "22738"},
    "16": {"name": "High Risk Drugs", "tags": ["ig_report_account", "ig_its_inappropriate", "selling_or_promoting_restricted_items", "selling_or_promoting_restricted_items-drugs"], "selected_tag_types": '["selling_or_promoting_restricted_items-drugs-high-risk"]', "jazoest": "22738"},
    "17": {"name": "Prescription Drugs", "tags": ["ig_report_account", "ig_its_inappropriate", "selling_or_promoting_restricted_items", "selling_or_promoting_restricted_items-drugs"], "selected_tag_types": '["selling_or_promoting_restricted_items-drugs-prescription"]', "jazoest": "22738"},
    "18": {"name": "Other Drugs", "tags": ["ig_report_account", "ig_its_inappropriate", "selling_or_promoting_restricted_items", "selling_or_promoting_restricted_items-drugs"], "selected_tag_types": '["selling_or_promoting_restricted_items-drugs-other"]', "jazoest": "22738"},
    "19": {"name": "Weapons Sales", "tags": ["ig_report_account", "ig_its_inappropriate", "selling_or_promoting_restricted_items"], "selected_tag_types": '["selling_or_promoting_restricted_items-weapons"]', "jazoest": "22738"},
    "20": {"name": "Animal Sales", "tags": ["ig_report_account", "ig_its_inappropriate", "selling_or_promoting_restricted_items"], "selected_tag_types": '["selling_or_promoting_restricted_items-animals"]', "jazoest": "22738"},
    "21": {"name": "Gambling", "tags": ["ig_report_account", "ig_its_inappropriate", "selling_or_promoting_restricted_items"], "selected_tag_types": '["ig_gambling"]', "jazoest": "22738"},
    "22": {"name": "Tobacco", "tags": ["ig_report_account", "ig_its_inappropriate", "selling_or_promoting_restricted_items"], "selected_tag_types": '["ig_tobacco"]', "jazoest": "22738"},
    "23": {"name": "Alcohol", "tags": ["ig_report_account", "ig_its_inappropriate", "selling_or_promoting_restricted_items"], "selected_tag_types": '["ig_alcohol"]', "jazoest": "22738"},
    "24": {"name": "Threat to Share Nude Images (U18) - Path 2", "tags": ["ig_report_account", "ig_its_inappropriate", "nudity_or_sexual_activity", "adult_content-threatening_to_share_nude_images"], "selected_tag_types": '["adult_content-threat_to_share_nude_images-u18-yes"]', "jazoest": "22738"},
    "25": {"name": "Prostitution", "tags": ["ig_report_account", "ig_its_inappropriate", "nudity_or_sexual_activity"], "selected_tag_types": '["adult_content-prostitution"]', "jazoest": "22738"},
    "26": {"name": "Sexual Exploitation (Under 18) - Path 2", "tags": ["ig_report_account", "ig_its_inappropriate", "nudity_or_sexual_activity", "adult_content-sexual_exploitation"], "selected_tag_types": '["violence_hate_or_exploitation-sexual_exploitation-yes"]', "jazoest": "22738"},
    "27": {"name": "Nudity or Sexual Activity", "tags": ["ig_report_account", "ig_its_inappropriate", "nudity_or_sexual_activity"], "selected_tag_types": '["adult_content-nudity_or_sexual_activity"]', "jazoest": "22738"},
    "28": {"name": "Financial Scam or Investment Fraud", "tags": ["ig_report_account", "ig_its_inappropriate", "ig_product_scam_fraud_v2"], "selected_tag_types": '["ig_scam_financial_investment"]', "jazoest": "22738"},
    "29": {"name": "Identity Theft Scam", "tags": ["ig_report_account", "ig_its_inappropriate", "ig_product_scam_fraud_v2"], "selected_tag_types": '["ig_scam_identity_theft"]', "jazoest": "22738"},
    "30": {"name": "Fake Goods/Services Scam", "tags": ["ig_report_account", "ig_its_inappropriate", "ig_product_scam_fraud_v2"], "selected_tag_types": '["ig_scam_fake_goods_services"]', "jazoest": "22738"},
    "31": {"name": "Physical Threats Scam", "tags": ["ig_report_account", "ig_its_inappropriate", "ig_product_scam_fraud_v2"], "selected_tag_types": '["ig_scam_physical_threats"]', "jazoest": "22738"},
    "32": {"name": "Suspicious Contact Scam", "tags": ["ig_report_account", "ig_its_inappropriate", "ig_product_scam_fraud_v2"], "selected_tag_types": '["ig_suspicious_contact"]', "jazoest": "22738"},
    "33": {"name": "Suspicious Links", "tags": ["ig_report_account", "ig_its_inappropriate", "ig_product_scam_fraud_v2"], "selected_tag_types": '["ig_suspicious_links"]', "jazoest": "22738"},
    "34": {"name": "Impersonation (Me)", "tags": ["ig_user_impersonation"], "selected_tag_types": '["ig_user_impersonation_me"]', "action_type": "2", "jazoest": "22738"}
}

class InstagramReporter:
    def __init__(self):
        self.base_url = "https://www.instagram.com"
        self.api_path = "/api/v1/web/reports/get_frx_prompt/"
        self.static_headers = {
            "Host": "www.instagram.com", "X-ASBD-ID": "359341", "Accept": "*/*",
            "X-Requested-With": "XMLHttpRequest", "Sec-Fetch-Site": "same-origin",
            "X-IG-Max-Touch-Points": "5", "X-IG-App-ID": "1217981644879628",
            "X-Instagram-AJAX": "1038695294", "Sec-Fetch-Mode": "cors",
            "Origin": "https://www.instagram.com",
            "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.3 Mobile/15E148 Safari/604.1",
            "Sec-Fetch-Dest": "empty", "Accept-Language": "en", "Priority": "u=3, i",
            "Accept-Encoding": "identity", "Connection": "keep-alive"
        }

    def validate_session(self, session_id: str) -> Optional[str]:
        if not session_id:
            return None
        try:
            temp_sess = requests.Session()
            temp_sess.cookies.set('sessionid', session_id, domain='.instagram.com')
            r = temp_sess.get(self.base_url + '/', headers={"User-Agent": self.static_headers["User-Agent"], "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en", "Accept-Encoding": "identity"}, timeout=30)
            if r.status_code != 200: return None
            csrf = temp_sess.cookies.get('csrftoken')
            if not csrf:
                m = re.search(r'"csrf_token":"([^"]+)"', r.text)
                if m: csrf = m.group(1)
            for p in [r'"username":"([^"]+)"', r'"config":\{[^}]*"username":"([^"]+)"', r'{"username":"([^"]+)"']:
                m = re.search(p, r.text)
                if m: return m.group(1)
            if csrf:
                h = self.static_headers.copy(); h.update({"X-CSRFToken": csrf, "Referer": self.base_url + "/", "Accept-Encoding": "identity"})
                a = temp_sess.get(f"{self.base_url}/api/v1/accounts/current_user/?edit=true", headers=h, timeout=15)
                if a.status_code == 200:
                    d = a.json()
                    if 'user' in d and d.get('status') == 'ok': return d['user'].get('username')
            return None
        except: return None
        finally:
            if 'temp_sess' in locals(): temp_sess.close()

    def report(self, target_user_id: str, session_id: str, report_type: Dict) -> bool:
        if not session_id or not target_user_id:
            return False

        try:
            sess = requests.Session()
            sess.cookies.set('sessionid', session_id, domain='.instagram.com')
            
            headers = self.static_headers.copy()
            headers.update({
                "Referer": "https://www.instagram.com/",
                "Content-Type": "application/x-www-form-urlencoded",
                "Accept-Encoding": "identity"
            })

            home_resp = sess.get(
                self.base_url + '/',
                headers={"User-Agent": headers["User-Agent"],
                         "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                         "Accept-Language": "en", "Accept-Encoding": "identity"},
                timeout=15
            )
            if home_resp.status_code != 200:
                return False

            csrf_token = sess.cookies.get('csrftoken')
            if not csrf_token:
                match = re.search(r'"csrf_token":"([^"]+)"', home_resp.text)
                if match:
                    csrf_token = match.group(1)
                    sess.cookies.set('csrftoken', csrf_token, domain='.instagram.com')
                else:
                    return False

            headers["X-CSRFToken"] = csrf_token

            context = None
            ctx_resp = sess.post(
                self.base_url + self.api_path,
                data={
                    'container_module': 'profilePage',
                    'entry_point': '1',
                    'location': '2',
                    'object_id': target_user_id,
                    'object_type': '5',
                    'frx_prompt_request_type': '1',
                },
                headers=headers,
                timeout=15
            )
            if ctx_resp.status_code == 200:
                try:
                    j = ctx_resp.json()
                    if 'response' in j and 'context' in j['response']:
                        context = j['response']['context']
                    elif 'context' in j:
                        context = j['context']
                except json.JSONDecodeError:
                    pass

            if not context:
                return False

            final_data = {
                'container_module': 'profilePage',
                'entry_point': '1',
                'location': '2',
                'object_id': target_user_id,
                'object_type': '5',
                'context': context,
                'selected_tag_types': report_type['selected_tag_types'],
                'frx_prompt_request_type': '2',
                'jazoest': report_type['jazoest']
            }
            if 'action_type' in report_type:
                final_data['action_type'] = report_type['action_type']

            final_resp = sess.post(
                self.base_url + self.api_path,
                data=final_data,
                headers=headers,
                timeout=15
            )
            if final_resp.status_code == 200:
                try:
                    return final_resp.json().get('status') == 'ok'
                except json.JSONDecodeError:
                    return final_resp.status_code == 200
            
            return False
        except Exception:
            return False
        finally:
            if 'sess' in locals():
                sess.close()


def get_user_id_from_username(username: str, session_id: str = None) -> Optional[str]:
    try:
        s = requests.Session()
        h = {"User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X)", "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "Accept-Language": "en", "Accept-Encoding": "identity"}
        if session_id: s.cookies.set('sessionid', session_id, domain='.instagram.com')
        r = s.get(f"https://i.instagram.com/api/v1/users/web_profile_info/?username={username}", headers={**h, "X-IG-App-ID": "1217981644879628"}, timeout=15)
        if r.status_code == 200:
            d = r.json()
            if 'data' in d and 'user' in d['data']: return str(d['data']['user']['id'])
        r = s.get(f"https://www.instagram.com/{username}/", headers=h, timeout=15)
        if r.status_code == 200:
            t = r.text
            for p in [r'"profilePage_(\d+)"', r'"id":"(\d+)"']:
                m = re.search(p, t)
                if m: return m.group(1)
        return None
    except: return None

rooms = {}
user_data_store = {}

class TeamMember:
    def __init__(self, uid, uname): self.user_id = uid; self.username = uname; self.sessions = []; self.selected_reports = []; self.is_ready = False

class TeamRoom:
    def __init__(self, hid, huname):
        self.room_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        self.host_id = hid; self.members = {}; self.target_username = None; self.target_id = None
        self.delay = 0; self.is_running = False; self.total_success = 0; self.total_failed = 0
        self.status_message_ids = {}; self.live_message_ids = {}; self.notifications = []; self.host_setup_complete = False
        self.session_pool = []

class UserSession:
    def __init__(self, cid):
        self.chat_id = cid; self.mode = None; self.session_ids = []; self.valid_sessions = []; self.session_usernames = {}
        self.target_username = None; self.target_id = None; self.selected_report_keys = []; self.delay = 0
        self.current_step = None; self.num_sessions_to_paste = 0; self.pasted_sessions_count = 0
        self.current_room_id = None; self.temp_member_data = None; self.is_active_process = False
        self.input_method = None; self.total_success = 0; self.total_failed = 0; self.msg_id = None
        self.running_join = False
    def reset(self):
        self.mode = None; self.session_ids = []; self.valid_sessions = []; self.session_usernames = {}
        self.target_username = None; self.target_id = None; self.selected_report_keys = []; self.delay = 0
        self.current_step = None; self.num_sessions_to_paste = 0; self.pasted_sessions_count = 0
        self.current_room_id = None; self.temp_member_data = None; self.is_active_process = False
        self.input_method = None; self.total_success = 0; self.total_failed = 0; self.msg_id = None
        self.running_join = False

def get_user_session(cid):
    if cid not in user_data_store: user_data_store[cid] = UserSession(cid)
    return user_data_store[cid]

def add_notification(room, text):
    room.notifications.append(f"[{time.strftime('%H:%M:%S')}] {text}")
    if len(room.notifications) > 3: room.notifications.pop(0)

def update_room_status(room):
    if not room.host_setup_complete: return
    notif_text = "\n".join(room.notifications) if room.notifications else "No recent activity."
    ml = ""; all_ready = True
    if not room.members: ml = "(No members)\n"; all_ready = False
    else:
        for m in room.members.values():
            st = "✅ Ready" if m.is_ready else "⏳ Not Ready"
            if not m.is_ready: all_ready = False
            ml += f"  {st} @{m.username}: {len(m.sessions)}s, {len(m.selected_reports)}r\n"
    status = f"📢 Room: `{room.room_id}` | Target: @{room.target_username or 'N/A'} | Delay: {room.delay}s\n\n**Members:**\n{ml}\n**Activity:**\n{notif_text}"
    hm = types.InlineKeyboardMarkup(row_width=2)
    if all_ready and room.target_id and not room.is_running: hm.add(types.InlineKeyboardButton("Start", callback_data="team_start"))
    if room.is_running: hm.add(types.InlineKeyboardButton("🛑 Stop", callback_data="stop_process"))
    hm.add(types.InlineKeyboardButton("❌ Cancel Room", callback_data="team_cancel"))
    mm = types.InlineKeyboardMarkup(); mm.add(types.InlineKeyboardButton("🚪 Leave Room", callback_data="team_leave"))
    for mid in list(room.members.keys()) + ([room.host_id] if room.host_id not in room.members else []):
        try:
            is_h = (mid == room.host_id); mk = hm if is_h else mm
            if mid in room.status_message_ids: bot.edit_message_text(status, mid, room.status_message_ids[mid], reply_markup=mk, parse_mode="Markdown")
            else: msg = bot.send_message(mid, status, reply_markup=mk, parse_mode="Markdown"); room.status_message_ids[mid] = msg.message_id
        except: pass

def send_report_type_selection(chat_id, message_id=None):
    us = get_user_session(chat_id)
    sel = []
    if us.mode == "team":
        mem = us.temp_member_data or (rooms[us.current_room_id].members.get(chat_id) if us.current_room_id in rooms else None)
        sel = mem.selected_reports if mem else []
    else: sel = us.selected_report_keys
    mk = types.InlineKeyboardMarkup()
    for k, v in REPORT_TYPES.items(): mk.add(types.InlineKeyboardButton(f"{'✅ ' if k in sel else ''}{v['name']}", callback_data=f"report_type_{k}"))
    mk.add(types.InlineKeyboardButton("Done", callback_data="report_type_done"))
    if message_id: bot.edit_message_text("Select report types:", chat_id, message_id, reply_markup=mk)
    else: bot.send_message(chat_id, "Select report types:", reply_markup=mk)

def notify_room(room, text):
    for mid in list(room.members.keys()) + ([room.host_id] if room.host_id not in room.members else []):
        try: bot.send_message(mid, f"[Room {room.room_id}] {text}")
        except: pass

@bot.message_handler(commands=['start'])
def start(message):
    cid = message.chat.id; us = get_user_session(cid)
    if us.is_active_process or us.current_room_id:
        mk = types.InlineKeyboardMarkup(); mk.add(types.InlineKeyboardButton("Yes, Reset", callback_data="force_reset"), types.InlineKeyboardButton("No, Continue", callback_data="ignore_start"))
        bot.send_message(cid, "⚠️ Active session. Reset?", reply_markup=mk); return
    us.reset(); show_main_menu(cid)

def show_main_menu(cid):
    gif_url = "https://i.pinimg.com/originals/8a/26/6a/8a266a935a82db27b3c75a8d6dab9b1a.gif"
    text = f"Welcome!\n{CREDITS}\nSelect mode:"
    bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    bot.answer_callback_query(call.id)
    
    if call.data == "mode_single":
        bot.send_message(call.message.chat.id, "You selected Single Mode")
    elif call.data == "mode_multi":
        bot.send_message(call.message.chat.id, "You selected Multi Mode")
    elif call.data == "mode_team":
        bot.send_message(call.message.chat.id, "You selected Team Mode")
    bot.send_animation(cid, animation=gif_url, caption=text, reply_markup=mk)
    
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    cid = call.message.chat.id; us = get_user_session(cid); data = call.data

    if data == "force_reset":
        if us.current_room_id in rooms:
            room = rooms[us.current_room_id]
            if cid == room.host_id:
                room.is_running = False
                notify_room(room, "⚠️ Room closed because Host reset.")
                del rooms[room.room_id]
            elif cid in room.members:
                if room.is_running:
                    room.session_pool = [sd for sd in room.session_pool if sd["mid"] != cid]
                for d in ['status_message_ids', 'live_message_ids']:
                    if cid in getattr(room, d):
                        try: bot.delete_message(cid, getattr(room, d)[cid])
                        except: pass
                        del getattr(room, d)[cid]
                del room.members[cid]
                notify_room(room, f"👤 @{call.from_user.username} left.")
                update_room_status(room)
        us.reset(); bot.edit_message_text("Reset.", cid, call.message.message_id); show_main_menu(cid); return
    if data == "ignore_start": bot.edit_message_text("Continuing...", cid, call.message.message_id); return

    if data.startswith("mode_"):
        us.mode = data.split("_")[1]
        if us.mode == "single": us.current_step = "awaiting_single_session_id"; bot.edit_message_text("Enter Session ID:", cid, call.message.message_id)
        elif us.mode == "multi":
            mk = types.InlineKeyboardMarkup(); mk.add(types.InlineKeyboardButton("Upload .txt", callback_data="multi_input_file"), types.InlineKeyboardButton("Paste Manually", callback_data="multi_input_manual"))
            bot.edit_message_text("How to add sessions?", cid, call.message.message_id, reply_markup=mk)
        elif us.mode == "team":
            mk = types.InlineKeyboardMarkup(); mk.add(types.InlineKeyboardButton("Upload .txt", callback_data="team_input_file"), types.InlineKeyboardButton("Paste Manually", callback_data="team_input_manual"))
            bot.edit_message_text("How to add sessions?", cid, call.message.message_id, reply_markup=mk)
        return

    if data in ["multi_input_file", "multi_input_manual"]:
        us.input_method = "file" if data == "multi_input_file" else "manual"
        if us.input_method == "file": us.current_step = "awaiting_session_file"; bot.edit_message_text("Upload .txt file:", cid, call.message.message_id)
        else: us.current_step = "awaiting_num_sessions"; bot.edit_message_text("How many sessions?", cid, call.message.message_id)
        return

    if data in ["team_input_file", "team_input_manual"]:
        us.input_method = "file" if data == "team_input_file" else "manual"
        us.temp_member_data = TeamMember(cid, call.from_user.username or call.from_user.first_name)
        mk = types.InlineKeyboardMarkup(); mk.add(types.InlineKeyboardButton("Create Room", callback_data="team_create"), types.InlineKeyboardButton("Join Room", callback_data="team_join"))
        bot.edit_message_text("Create or Join?", cid, call.message.message_id, reply_markup=mk)
        return

    if data == "team_create":
        room = TeamRoom(cid, call.from_user.username or call.from_user.first_name); rooms[room.room_id] = room
        us.current_room_id = room.room_id
        if us.input_method == "file": us.current_step = "awaiting_session_file"; bot.edit_message_text(f"Room `{room.room_id}` created! Upload .txt:", cid, call.message.message_id, parse_mode="Markdown")
        else: us.current_step = "awaiting_num_sessions"; bot.edit_message_text(f"Room `{room.room_id}` created! How many sessions?", cid, call.message.message_id, parse_mode="Markdown")
        return
    if data == "team_join": us.current_step = "awaiting_room_code"; bot.edit_message_text("Enter Room Code:", cid, call.message.message_id); return

    if data == "team_leave":
        room = rooms.get(us.current_room_id)
        if room and cid in room.members:
            nm = room.members[cid].username
            if room.is_running:
                room.session_pool = [sd for sd in room.session_pool if sd["mid"] != cid]
            del room.members[cid]
            for d in ['status_message_ids', 'live_message_ids']:
                if cid in getattr(room, d):
                    try: bot.delete_message(cid, getattr(room, d)[cid])
                    except: pass
                    del getattr(room, d)[cid]
            add_notification(room, f"👋 @{nm} left."); update_room_status(room); us.reset()
            bot.send_message(cid, "Left room."); show_main_menu(cid)
        return

    if data == "team_cancel":
        room = rooms.get(us.current_room_id)
        if room and cid == room.host_id:
            room.is_running = False
            for mid in list(room.members.keys()):
                try:
                    bot.send_message(mid, "🛑 Room cancelled by Host.")
                    for d in ['status_message_ids', 'live_message_ids']:
                        if mid in getattr(room, d):
                            try: bot.delete_message(mid, getattr(room, d)[mid])
                            except: pass
                    if mid in user_data_store:
                        user_data_store[mid].reset()
                        if mid != room.host_id:
                            show_main_menu(mid)
                except: pass
            if room.room_id in rooms: del rooms[room.room_id]
            us.reset()
            bot.send_message(cid, "Room cancelled.")
            show_main_menu(cid)
        return

    if data == "stop_process":
        room = rooms.get(us.current_room_id)
        if room and cid == room.host_id:
            room.is_running = False
            add_notification(room, "🛑 Stopped by Host.")
            update_room_status(room)
            for mid in list(room.members.keys()):
                try:
                    if mid in room.live_message_ids:
                        bot.edit_message_text(f"🛑 Stopped by Host\nTarget: @{room.target_username}\n\nSuccess: {room.total_success}\nFailed: {room.total_failed}", mid, room.live_message_ids[mid])
                except: pass
        else:
            us.is_active_process = False
            markup = types.InlineKeyboardMarkup()
            markup.add(types.InlineKeyboardButton("▶️ Resume", callback_data="resume_process"),
                       types.InlineKeyboardButton("❌ Cancel", callback_data="cancel_process"))
            bot.edit_message_text("⏸️ Process paused.", cid, call.message.message_id, reply_markup=markup)
        return

    if data == "resume_process":
        us.is_active_process = True
        us.msg_id = None
        threading.Thread(target=start_reporting_process, args=(cid,), daemon=True).start()
        bot.edit_message_text("▶️ Resuming...", cid, call.message.message_id)
        return

    if data == "cancel_process": us.is_active_process = False; us.reset(); bot.edit_message_text("Cancelled.", cid, call.message.message_id); show_main_menu(cid); return

    if data.startswith("report_type_"):
        key = data.split("_")[2]
        if key == "done":
            if us.mode == "team":
                room = rooms.get(us.current_room_id)
                if not room: return
                mem = room.members.get(cid) or us.temp_member_data
                if not mem or not mem.selected_reports: bot.answer_callback_query(call.id, "Select at least one!"); return
                mem.is_ready = bool(mem.sessions)
                if cid not in room.members:
                    room.members[cid] = mem
                    if room.is_running:
                        for s in mem.sessions:
                            room.session_pool.append({"id": s, "mid": cid, "username": mem.username, "reports": mem.selected_reports})
                        add_notification(room, f" @{mem.username} joined the attack!")
                        update_room_status(room)
                    else:
                        if room.host_setup_complete: add_notification(room, f"👤 @{mem.username} joined.")
                else:
                    if room.is_running:
                        room.session_pool = [sd for sd in room.session_pool if sd["mid"] != cid]
                        for s in mem.sessions:
                            room.session_pool.append({"id": s, "mid": cid, "username": mem.username, "reports": mem.selected_reports})
                        add_notification(room, f"🔄 @{mem.username} updated.")
                    else:
                        if room.host_setup_complete: add_notification(room, f"✅ @{mem.username} is ready.")
                us.current_step = None
                if cid == room.host_id: room.host_setup_complete = True; bot.edit_message_text("Setup complete!", cid, call.message.message_id); update_room_status(room)
                else: bot.edit_message_text("Ready! Waiting for Host.", cid, call.message.message_id); update_room_status(room)
            else:
                if not us.selected_report_keys: bot.answer_callback_query(call.id, "Select at least one!"); return
                send_summary_and_start(cid)
        else:
            if us.mode == "team":
                room = rooms.get(us.current_room_id); mem = room.members.get(cid) or us.temp_member_data
                if mem:
                    if key in mem.selected_reports: mem.selected_reports.remove(key)
                    else: mem.selected_reports.append(key)
                    send_report_type_selection(cid, call.message.message_id)
            else:
                if key in us.selected_report_keys: us.selected_report_keys.remove(key)
                else: us.selected_report_keys.append(key)
                send_report_type_selection(cid, call.message.message_id)
        return

    if data == "team_start":
        room = rooms.get(us.current_room_id)
        if not room or cid != room.host_id: return
        if not all(m.is_ready for m in room.members.values()): bot.answer_callback_query(call.id, "Not all ready!"); return
        room.is_running = True; us.is_active_process = True; add_notification(room, "Started!"); update_room_status(room)
        threading.Thread(target=run_team_process, args=(room,), daemon=True).start()
        return

@bot.message_handler(content_types=['document'])
def handle_document(message):
    cid = message.chat.id; us = get_user_session(cid)
    if us.current_step == "awaiting_session_file" and message.document.file_name.endswith('.txt'):
        fi = bot.get_file(message.document.file_id); content = bot.download_file(fi.file_path).decode('utf-8')
        sessions = [s.strip() for s in content.splitlines() if s.strip()]
        if not sessions: bot.reply_to(message, "Empty file!"); return
        bot.reply_to(message, f"[*] Found {len(sessions)}. Validating...")
        valid = []
        reporter = InstagramReporter()
        for i, s in enumerate(sessions):
            uname = reporter.validate_session(s)
            if uname: valid.append(s); us.session_usernames[s] = uname; bot.send_message(cid, f"[+] {i+1}: @{uname}")
            else: bot.send_message(cid, f"[-] {i+1}: Invalid")
        if not valid:
            bot.send_message(cid, "❌ No valid sessions!")
            if us.mode == "team" and us.current_room_id in rooms:
                room = rooms[us.current_room_id]
                if room.host_id == cid:
                    del rooms[room.room_id]
                    bot.send_message(cid, "Room deleted because no valid sessions.")
                us.current_room_id = None
            us.reset(); show_main_menu(cid)
            return
        us.session_ids = valid; us.valid_sessions = valid
        if us.mode == "team":
            us.temp_member_data.sessions = valid
            room = rooms.get(us.current_room_id)
            if room:
                if room.is_running:
                    add_notification(room, f"📦 @{us.temp_member_data.username} added {len(valid)} sessions to the attack!")
                    update_room_status(room)
                if us.running_join:
                    us.current_step = "awaiting_report_type_selection"; send_report_type_selection(cid)
                else:
                    if room.host_setup_complete and not room.is_running: add_notification(room, f"📦 @{us.temp_member_data.username} added {len(valid)} sessions."); update_room_status(room)
                    if cid == room.host_id: us.current_step = "awaiting_delay"; bot.send_message(cid, "Enter delay (seconds):")
                    else: us.current_step = "awaiting_report_type_selection"; send_report_type_selection(cid)
        else: us.current_step = "awaiting_delay"; bot.send_message(cid, "Enter delay (seconds):")

@bot.message_handler(func=lambda m: True)
def handle_message(message):
    cid = message.chat.id; us = get_user_session(cid); text = message.text.strip()

    if us.current_step == "awaiting_single_session_id":
        rep = InstagramReporter()
        uname = rep.validate_session(text)
        if uname: us.session_ids = [text]; us.valid_sessions = [text]; us.session_usernames[text] = uname; us.current_step = "awaiting_delay"; bot.send_message(cid, f"[+] @{uname}\nEnter delay:")
        else: bot.send_message(cid, "[-] Invalid!")
        return

    if us.current_step == "awaiting_num_sessions":
        try:
            n = int(text)
            if n <= 0: raise ValueError
            us.num_sessions_to_paste = n; us.pasted_sessions_count = 0; us.session_ids = []; us.current_step = "awaiting_manual_session_paste"
            bot.send_message(cid, "Enter Session 1:")
        except: bot.send_message(cid, "Invalid number!")
        return

    if us.current_step == "awaiting_manual_session_paste":
        us.session_ids.append(text); us.pasted_sessions_count += 1
        if us.pasted_sessions_count >= us.num_sessions_to_paste:
            bot.send_message(cid, f"[*] Validating {us.num_sessions_to_paste}...")
            valid = []
            reporter = InstagramReporter()
            for i, s in enumerate(us.session_ids):
                uname = reporter.validate_session(s)
                if uname: valid.append(s); us.session_usernames[s] = uname; bot.send_message(cid, f"[+] {i+1}: @{uname}")
                else: bot.send_message(cid, f"[-] {i+1}: Invalid")
            if not valid:
                bot.send_message(cid, "❌ No valid sessions!")
                if us.mode == "team" and us.current_room_id in rooms:
                    room = rooms[us.current_room_id]
                    if room.host_id == cid:
                        del rooms[room.room_id]
                        bot.send_message(cid, "Room deleted because no valid sessions.")
                    us.current_room_id = None
                us.reset(); show_main_menu(cid)
                return
            us.valid_sessions = valid
            if us.mode == "team":
                us.temp_member_data.sessions = valid
                room = rooms.get(us.current_room_id)
                if room:
                    if room.is_running:
                        add_notification(room, f"📦 @{us.temp_member_data.username} added {len(valid)} sessions to the attack!")
                        update_room_status(room)
                    if us.running_join:
                        us.current_step = "awaiting_report_type_selection"; send_report_type_selection(cid)
                    else:
                        if room.host_setup_complete and not room.is_running: add_notification(room, f"📦 @{us.temp_member_data.username} added sessions."); update_room_status(room)
                        if cid == room.host_id: us.current_step = "awaiting_delay"; bot.send_message(cid, "Enter delay:")
                        else: us.current_step = "awaiting_report_type_selection"; send_report_type_selection(cid)
            else: us.current_step = "awaiting_delay"; bot.send_message(cid, "Enter delay:")
        else: bot.send_message(cid, f"Enter Session {us.pasted_sessions_count + 1}:")
        return

    if us.current_step == "awaiting_delay":
        try: d = int(text); us.delay = max(0, d); room = rooms.get(us.current_room_id)
        except: bot.send_message(cid, "Invalid!"); return
        if room: room.delay = us.delay
        us.current_step = "awaiting_target_username"; bot.send_message(cid, "Enter Target Username:")
        return

    if us.current_step == "awaiting_target_username":
        us.target_username = text; room = rooms.get(us.current_room_id)
        if room: room.target_username = text
        bot.send_message(cid, f"[*] Fetching ID for @{text}...")
        tid = get_user_id_from_username(text, us.valid_sessions[0] if us.valid_sessions else None)
        if not tid: bot.send_message(cid, "Not found!"); return
        us.target_id = tid
        if room: room.target_id = tid
        us.current_step = "awaiting_report_type_selection"; send_report_type_selection(cid)
        return

    if us.current_step == "awaiting_room_code":
        room = rooms.get(text.upper())
        if not room: bot.send_message(cid, "Invalid code!"); return
        us.current_room_id = room.room_id
        us.temp_member_data = TeamMember(cid, message.from_user.username or message.from_user.first_name)
        if room.is_running:
            us.running_join = True
            bot.send_message(cid, "Room is running. You will join the attack directly after setup.")
            if us.input_method == "file":
                us.current_step = "awaiting_session_file"; bot.send_message(cid, "Upload .txt file:")
            else:
                us.current_step = "awaiting_num_sessions"; bot.send_message(cid, "How many sessions?")
        else:
            if room.host_setup_complete: add_notification(room, f"👤 @{us.temp_member_data.username} joining..."); update_room_status(room)
            if us.input_method == "file": us.current_step = "awaiting_session_file"; bot.send_message(cid, "Upload .txt file:")
            else: us.current_step = "awaiting_num_sessions"; bot.send_message(cid, "How many sessions?")
        return

def run_team_process(room):
    room.session_pool = []
    for mid, m in room.members.items():
        for s in m.sessions:
            room.session_pool.append({"id": s, "mid": mid, "username": m.username, "reports": m.selected_reports})
    if not room.session_pool: return
    room.total_success = room.total_failed = 0
    reporter = InstagramReporter()

    while room.is_running and room.session_pool:
        for sd in list(room.session_pool):
            if not room.is_running: break
            
            session_ok = True
            for rk in sd["reports"]:
                if not room.is_running: break
                ok = reporter.report(room.target_id, sd["id"], REPORT_TYPES[rk])
                if ok:
                    room.total_success += 1
                else:
                    room.total_failed += 1
                    session_ok = False
                    break

                ml = ""
                for mid, m in room.members.items():
                    ml += f"  {'✅' if m.is_ready else '⏳'} @{m.username}: {len(m.sessions)}s\n"
                status = f"Live\nTarget: @{room.target_username}\nSession: @{sd['username']}\nReport: {REPORT_TYPES[rk]['name']}\n\nSuccess: {room.total_success}\nFailed: {room.total_failed}\n\nMembers:\n{ml}"
                for mid in list(room.members.keys()):
                    try:
                        if mid in room.live_message_ids: bot.edit_message_text(status, mid, room.live_message_ids[mid])
                        else: msg = bot.send_message(mid, status); room.live_message_ids[mid] = msg.message_id
                    except: pass
                if room.delay > 0: time.sleep(room.delay)
            
            if not session_ok:
                room.session_pool.remove(sd)
                mid = sd["mid"]
                if mid in room.members and sd["id"] in room.members[mid].sessions:
                    room.members[mid].sessions.remove(sd["id"])
                add_notification(room, f"⚠️ @{sd['username']} lost session.")
                update_room_status(room)

    room.is_running = False
    if room.notifications and "Stopped" not in room.notifications[-1]:
        add_notification(room, "Process ended (no sessions).")
        update_room_status(room)

def send_summary_and_start(cid):
    us = get_user_session(cid)
    bot.send_message(cid, f"Mode: {us.mode}\nTarget: @{us.target_username}\nDelay: {us.delay}s\nStarting...")
    us.is_active_process = True
    threading.Thread(target=start_reporting_process, args=(cid,), daemon=True).start()

def start_reporting_process(cid):
    us = get_user_session(cid)
    if us.mode == "single": run_single_mode_bot(cid)
    elif us.mode == "multi": run_multi_mode_bot(cid)

def run_single_mode_bot(cid):
    us = get_user_session(cid)
    rep = InstagramReporter()
    if us.session_ids:
        test_uname = rep.validate_session(us.session_ids[0])
        if not test_uname:
            bot.send_message(cid, "⚠️ Session expired.")
            us.is_active_process = False
            return
    us.total_success = us.total_failed = 0
    while us.is_active_process:
        for key in us.selected_report_keys:
            if not us.is_active_process: break
            ok = rep.report(us.target_id, us.session_ids[0], REPORT_TYPES[key])
            if ok: us.total_success += 1
            else: us.total_failed += 1
            txt = f"Single Live\nTarget: @{us.target_username}\nSession: @{us.session_usernames.get(us.session_ids[0], 'unknown')}\nReport: {REPORT_TYPES[key]['name']}\n\nSuccess: {us.total_success}\nFailed: {us.total_failed}"
            mk = types.InlineKeyboardMarkup(row_width=2); mk.add(types.InlineKeyboardButton("🛑 Stop", callback_data="stop_process"), types.InlineKeyboardButton("❌ Cancel", callback_data="cancel_process"))
            if us.msg_id:
                try: bot.edit_message_text(txt, cid, us.msg_id, reply_markup=mk)
                except: pass
            else: msg = bot.send_message(cid, txt, reply_markup=mk); us.msg_id = msg.message_id
            if us.delay > 0: time.sleep(us.delay)

def run_multi_mode_bot(cid):
    us = get_user_session(cid)
    active = us.valid_sessions.copy(); us.total_success = us.total_failed = 0
    rep = InstagramReporter()
    while active and us.is_active_process:
        sid = active.pop(0)
        if not rep.validate_session(sid):
            bot.send_message(cid, f"⚠️ Session expired.")
            continue
        for key in us.selected_report_keys:
            if not us.is_active_process: break
            ok = rep.report(us.target_id, sid, REPORT_TYPES[key])
            if ok: us.total_success += 1
            else: us.total_failed += 1
            txt = f"Multi Live\nTarget: @{us.target_username}\nSession: @{us.session_usernames.get(sid, 'unknown')}\nReport: {REPORT_TYPES[key]['name']}\n\nSuccess: {us.total_success}\nFailed: {us.total_failed}"
            mk = types.InlineKeyboardMarkup(row_width=2); mk.add(types.InlineKeyboardButton("🛑 Stop", callback_data="stop_process"), types.InlineKeyboardButton("❌ Cancel", callback_data="cancel_process"))
            if us.msg_id:
                try: bot.edit_message_text(txt, cid, us.msg_id, reply_markup=mk)
                except: pass
            else: msg = bot.send_message(cid, txt, reply_markup=mk); us.msg_id = msg.message_id
            if us.delay > 0: time.sleep(us.delay)
        active.append(sid)

if __name__ == "__main__":
    print("Bot running...")
    while True:
        try: bot.infinity_polling(timeout=60, long_polling_timeout=60)
        except Exception as e: print(f"Error: {e}"); time.sleep(5)
