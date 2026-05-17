#!/data/data/com.termux/files/usr/bin/python3
# -*- coding: utf-8 -*-

import os
import sys
import time
import webbrowser
import subprocess

R = '\033[91m'
G = '\033[92m'
C = '\033[96m'
Y = '\033[93m'
W = '\033[97m'
BR = '\033[1m'
RS = '\033[0m'

def clear():
    os.system('clear')

def spinner(duration=1.5, text=""):
    chars = "|/-\\"
    end = time.time() + duration
    i = 0
    while time.time() < end:
        sys.stdout.write(f'\r{BR}{C}⚡ {text} {chars[i%4]} {RS}')
        sys.stdout.flush()
        time.sleep(0.08)
        i += 1
    sys.stdout.write('\r' + ' '*50 + '\r')
    sys.stdout.flush()

def progress_bar(text="PROCESSING", sec=1.5):
    for i in range(21):
        bar = f"{G}{'█'*i}{W}{'░'*(20-i)}{RS}"
        sys.stdout.write(f'\r{BR}{R}▶ {RS}{Y}{text}{RS} {bar} {C}{i*5}%{RS}')
        sys.stdout.flush()
        time.sleep(sec/20)
    print()

def show_banner():
    clear()
    b = f'''{R}
███████╗██╗██╗     ███████╗     ██████╗██████╗  █████╗ ███████╗████████╗
██╔════╝██║██║     ██╔════╝    ██╔════╝██╔══██╗██╔══██╗██╔════╝╚══██╔══╝
█████╗  ██║██║     █████╗      ██║     ██████╔╝███████║█████╗     ██║   
██╔══╝  ██║██║     ██╔══╝      ██║     ██╔══██╗██╔══██║██╔══╝     ██║   
██║     ██║███████╗███████╗    ╚██████╗██║  ██║██║  ██║██║        ██║   
╚═╝     ╚═╝╚══════╝╚══════╝     ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝        ╚═╝   {RS}'''
    print(b)
    print(f'{BR}{R}═══════════════════════════════════════════════════════════{RS}')
    print(f'{BR}{C}⚡ FILE EXPLOITS AATACK ⚡{RS}')
    print(f'{BR}{R}═══════════════════════════════════════════════════════════{RS}')
    print(f'\n{G}┌─────────────────────────────────────────────────────┐{RS}')
    print(f'{G}│{RS}    {BR}{R}🔥 DEVELOPER :{RS} {BR}{C}SYSTEM HACKZ (HACKERAI){RS}      {G}│{RS}')
    print(f'{G}│{RS}    {BR}{R}🔥 BANNER    :{RS} {BR}{Y}xFILE EXPLOITv2.0{RS}            {G}│{RS}')
    print(f'{G}└─────────────────────────────────────────────────────┘{RS}')
    print(f'\n{BR}{W}{"═"*55}{RS}')

def make_html(link):
    return f'''<!DOCTYPE html>
<html>
<head>
    <meta http-equiv="refresh" content="1; url={link}">
    <style>
        * {{
            margin: 0;
            padding: 0;
        }}
        body {{
            background: black;
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }}
        .spinner {{
            width: 50px;
            height: 50px;
            border: 4px solid transparent;
            border-top: 4px solid white;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }}
        @keyframes spin {{
            0% {{ transform: rotate(0deg); }}
            100% {{ transform: rotate(360deg); }}
        }}
    </style>
</head>
<body>
    <div class="spinner"></div>
</body>
</html>'''

def main():
    show_banner()
    
    print(f'\n{BR}{R}[?]{RS} {BR}{Y}TARGET FILE NAME (e.g., CP ya /sdcard/CP/file):{RS}')
    print(f'{BR}{C}╰─➤{RS} ', end='')
    fname = input().strip()
    if not fname:
        fname = 'index'
    
    print(f'\n{BR}{R}[?]{RS} {BR}{Y}HIDDEN VARUS LINK EMBED:{RS}')
    print(f'{BR}{C}╰─➤{RS} ', end='')
    link = input().strip()
    if not link:
        link = 'https://infom.onrender.com/'
    
    final_name = fname
    if '/' in fname:
        parent_dir = os.path.dirname(fname)
        base_name = os.path.basename(fname)
        if not base_name.endswith('.html'):
            base_name += '.html'
        final_name = os.path.join(parent_dir, base_name)
        if parent_dir and not os.path.exists(parent_dir):
            try:
                os.makedirs(parent_dir, exist_ok=True)
            except:
                final_name = base_name
    else:
        if not fname.endswith('.html'):
            final_name = fname + '.html'
    
    print(f'\n{BR}{C}[→]{RS} {Y}HTML FILE BANA RAHA HAI...{RS}')
    spinner(1.5, 'GENERATING HTML')
    
    try:
        with open(final_name, 'w', encoding='utf-8') as f:
            f.write(make_html(link))
    except:
        final_name = os.path.basename(final_name)
        with open(final_name, 'w', encoding='utf-8') as f:
            f.write(make_html(link))
    
    progress_bar('SAVING FILE', 1.5)
    
    try:
        webbrowser.open(f'file://{os.path.abspath(final_name)}')
    except:
        try:
            subprocess.run(['termux-open', final_name], capture_output=True)
        except:
            pass
    
    abspath = os.path.abspath(final_name)
    print(f'\n{BR}{G}╔{"═"*57}╗{RS}')
    print(f'{BR}{G}║{RS}  {BR}{R}🔥 FILE SAVE AND PATH CAMMND🔥{RS}                  {BR}{G}║{RS}')
    print(f'{BR}{G}╠{"═"*57}╣{RS}')
    print(f'{BR}{G}║{RS}  📁 {BR}{C}{abspath}{RS}  {BR}{G}║{RS}')
    print(f'{BR}{G}╠{"═"*57}╣{RS}')
    print(f'{BR}{G}║{RS}  {BR}{Y}📌 COMMAND:{RS}  {BR}{G}termux-open {final_name}{RS}       {BR}{G}║{RS}')
    print(f'{BR}{G}╚{"═"*57}╝{RS}')
    
    if link:
        print(f'\n{BR}{C}[→]{RS} {Y}SCESSFULLY...{RS}')
        spinner(1.0, 'REDIRECTING')
        try:
            webbrowser.open(link)
        except:
            subprocess.run(['termux-open-url', link], capture_output=True)
    
    print(f'\n{BR}{G}{"═"*57}{RS}')
    print(f'{BR}{R}🔥 DONE! 🔥{RS}')
    print(f'{BR}{G}{"═"*57}{RS}\n')

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f'\n\n{BR}{R}[!] EXIT{RS}')
        sys.exit(0)
    except Exception as e:
        print(f'\n{BR}{R}[!] ERROR: {e}{RS}')
        sys.exit(1)