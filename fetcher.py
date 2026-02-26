import os
import time
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException
from webdriver_manager.chrome import ChromeDriverManager
from tqdm import tqdm

# SETUP SELENIUM CHROME
options = Options()
options.add_argument("--headless")  # remove this line if you want to see browser
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# OPEN PAGE
url = "https://www.gbif.org/occurrence/gallery?q=Paracentrotus%20lividus&taxon_key=2278845&taxon_key=2278852"
driver.get(url)
time.sleep(5)

# LOOP: CLICK 'MORE' UNTIL IT DISAPPEARS
prev_img_count = 0
stagnant_rounds = 0

while True:
    try:
        # Scroll to bottom to expose 'More'
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)

        # Click the "More" button
        try:
            more_button = driver.find_element(By.XPATH, "//div[@ng-click='occGallery.loadMore()']")
            driver.execute_script("arguments[0].click();", more_button)
        except NoSuchElementException:
            print("✅ 'More' button not found. Probably reached end.")
            break

        # Wait up to 10 seconds, polling for new image count
        success = False
        for _ in range(5):  # 5 tries × 2s = 10s max
            time.sleep(2)
            current_img_count = len(driver.find_elements(By.TAG_NAME, "img"))
            if current_img_count > prev_img_count:
                prev_img_count = current_img_count
                success = True
                stagnant_rounds = 0
                break

        if not success:
            stagnant_rounds += 1
            print(f"⚠️ No new images loaded after 'More'. Round {stagnant_rounds}/3.")
            if stagnant_rounds >= 3:
                print("✅ All images likely loaded or loading stuck.")
                break

    except Exception as e:
        print(f"❌ Error during scroll/click: {e}")
        break


# EXTRACT IMAGE URLS
img_elements = driver.find_elements(By.TAG_NAME, "img")
img_urls = [
    img.get_attribute("data-src") or img.get_attribute("src")
    for img in img_elements
    if img.get_attribute("src") and "media" in img.get_attribute("src")
]
driver.quit()

print(f"🖼️ Found {len(img_urls)} images.")

# DOWNLOAD IMAGES
output_dir = "gbif_paracentrotus_images"
os.makedirs(output_dir, exist_ok=True)

for idx, url in enumerate(tqdm(set(img_urls))):
    try:
        ext = ".jpg" if ".jpg" in url else ".png"
        img_data = requests.get(url).content
        with open(f"{output_dir}/img_{idx}{ext}", "wb") as f:
            f.write(img_data)
    except Exception as e:
        print(f"❌ Failed to download {url}: {e}")

print(f"✅ Finished downloading {len(img_urls)} images to: {output_dir}")
