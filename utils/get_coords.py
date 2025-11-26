from PIL import Image
import matplotlib.pyplot as plt

# Load your campus map image (must be in the same folder)
img = Image.open("campus_map_base.png")

fig, ax = plt.subplots()
ax.imshow(img)
ax.set_title("Click each building → type its name in the console.\nClose the window when done.")

coords = {}

def onclick(event):
    if event.xdata is not None and event.ydata is not None:
        x, y = int(event.xdata), int(event.ydata)
        ax.plot(x, y, 'ro')  # mark on image
        plt.draw()

        # ask for building name in console
        name = input(f"Clicked at ({x}, {y}) → Enter building name: ").strip()
        if name:
            coords[name] = (x, y)
            print(f"Saved: {name} → ({x}, {y})")

# connect click event
fig.canvas.mpl_connect('button_press_event', onclick)
plt.show()

# print all results
print("\n🗺️ Final Building Coordinates:")
for name, (x, y) in coords.items():
    print(f"{name}: ({x}, {y})")

# save to file
with open("building_coords.txt", "w") as f:
    for name, (x, y) in coords.items():
        f.write(f"{name}: ({x}, {y})\n")

print("\n✅ All coordinates saved to 'building_coords.txt'")
