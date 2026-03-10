import urllib.request, os

os.makedirs("images", exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}

images = [
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/80ea28ab-51cb-496a-9832-25e3aa22b2da/151-hilltop-road-black-mountain-20-edit.jpg", "images/151-hilltop-road-black-mountain-20-edit.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/b50af32e-45f9-46df-9eff-dec39f13cf1c/151-hilltop-road-black-mountain-21-edit.jpg", "images/151-hilltop-road-black-mountain-21-edit.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/1a4573f6-eb92-46ae-b3f5-b226c9754baf/151-hilltop-road-black-mountain-30.jpg", "images/151-hilltop-road-black-mountain-30.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/1099cb17-4f1e-4713-a10d-7dcb2fc7b483/151-hilltop-road-black-mountain-24.jpg", "images/151-hilltop-road-black-mountain-24.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/837cf021-32b9-4d55-a53e-08ff3eba9392/DSC_1382.jpg", "images/DSC_1382.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/9bf2d016-dd17-4060-992d-ebf797ce44fe/DSC_1506.jpg", "images/DSC_1506.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/48a5cffb-89bd-421b-82e6-7d8cdcbb1e89/DSC_1560.jpg", "images/DSC_1560.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/165c6da3-5ed4-42b2-9c99-d2fd9461dff9/DSC_1462.jpg", "images/DSC_1462.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/b57464ed-b8ff-43b8-9430-a129329de821/DSC_1489.jpg", "images/DSC_1489.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/17bdb9ff-3e4c-46a5-97ec-735da633a59b/CAM1463.jpg", "images/CAM1463.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/b42af7d5-6958-44d2-aeb3-ae77d5cb76ea/CAM1771.jpg", "images/CAM1771.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/f5cd5217-b8e4-4475-953d-4baf7dc7682e/CAM1877.jpg", "images/CAM1877.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/36909e21-d558-4eb1-a681-e73f3b2615aa/CAM1601.jpg", "images/CAM1601.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/ccb5227d-9b7b-400b-a32e-4911bd73fd9d/CAM1919.jpg", "images/CAM1919.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/fca2e1be-49e9-44de-9036-72f56e9b52a1/CAM1783.jpg", "images/CAM1783.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/5abb48b8-d416-43b7-8e0f-7fd92f0c8212/DSC_9158.jpg", "images/DSC_9158.jpg"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/1677297269067-O9L5H4OR83APMWAVZ6P5/dining.png", "images/dining.png"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/d1d41d16-cc47-4814-bc3a-1396ddab464f/Barad-interiors-cabin-DSC_0578-edit.png", "images/Barad-interiors-cabin-DSC_0578-edit.png"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/169691df-5260-40bb-9583-771c2481fc4e/Screenshot+2025-07-15+at+5.54.49%E2%80%AFPM.png", "images/designer-portrait.png"),
    ("https://images.squarespace-cdn.com/content/v1/63f7e80c9f5ce553031ab9cc/12242fb6-3105-4173-8b6f-05b086a77137/design-style-influences.png", "images/design-style-influences.png"),
]

for url, dest in images:
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            with open(dest, "wb") as f:
                f.write(resp.read())
        size_kb = os.path.getsize(dest) / 1024
        print(f"  OK  {dest} ({size_kb:.0f} KB)")
    except Exception as e:
        print(f"  FAIL {dest}: {e}")

print(f"\nDone. {len(os.listdir('images'))} files in images/")
