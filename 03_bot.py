import pyautogui
import time
import pyperclip
import google.generativeai as genai
import re

# configuration
API_KEY = "AIzaSyC3duOAqFhmyY90yc_RnJ2Ea-1pWaiBUcM"
MY_NAME = "Jarvis"  # Apna naam likho jo chat me dikh raha ho
CHECK_INTERVAL = 5  # Kitne seconds baad check kare


# Configure Google Gemini API
genai.configure(api_key="AIzaSyC3duOAqFhmyY90yc_RnJ2Ea-1pWaiBUcM")  # apni API key yahan lagao
model = genai.GenerativeModel("gemini-1.5-flash")


last_processed_message = ""

def get_last_sender_and_message(chat_log):
    """
    Chat ka last sender aur uska message return karega.
    Automatically naam aur text detect karega.
    """
    # Chat ko lines me tod do
    lines = chat_log.strip().split("\n")
    for line in reversed(lines):
        match = re.match(r"\[(.*?)\]\s*(.*?):\s*(.*)", line)
        if match:
            timestamp, sender, message = match.groups()
            return sender.strip(), message.strip()
    return None, None

# step 1: Click on the chrome icon at coordinate (1639, 1412)
pyautogui.click(673, 268)
time.sleep(1) # wait for 1 second to ensure the click is registered


while True:
    time.sleep(CHECK_INTERVAL)
    # step 2: Drag the mouse from (1003, 237) to (2187, 1258) to select the text
    pyautogui.moveTo(673, 268)
    pyautogui.dragTo(1506, 925, duration=1.0, button='left') #Drag for 1 second

    #step 3: Copy the selected text to the clipboard
    pyautogui.hotkey('ctrl', 'c')
    pyautogui.click(1650,813)
    time.sleep(1) # wait for 1 second to ensure the copy is complete

    # step 4: Retrive the text from the clipboard and store it in a variable 
    chat_history = pyperclip.paste()
    print("\n[Chat History Copied]")
    print(chat_history)  # print the copied text to verify

     # Last sender & message
    sender, last_message = get_last_sender_and_message(chat_history)
    if not sender or not last_message:
        continue

    # Check: Apna message ya repeat na ho
    if sender == MY_NAME or last_message == last_processed_message:
        print("[Skipped] Apna message ya already processed.")
        continue

    # Store processed message
    last_processed_message = last_message


    # Step 6: Get reply from Gemini
    response = model.generate_content([
    "You are a helpful assistant named Jarvis skilled in general tasks like Alexa and Google Cloud.",
    chat_history])
    
    reply = response.text.strip()
    print(f"{MY_NAME} Reply:", reply)


# Step 6: Agar reply mil gaya hai to usko clipboard me daalo
    if reply:
        pyperclip.copy(reply)

    # Step 7: Paste karo ya direct type karo
    # Pehle try paste (ctrl+v)
    #pyautogui.hotkey('ctrl', 'v')

    # Agar koi dikkat ho to direct type karne ka backup:
        pyautogui.write(reply)
        time.sleep(0.5)

    # Step 8: Enter press karo
        pyautogui.press('enter')
   


