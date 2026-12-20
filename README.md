# 🧪 The Locked Lab (Pure Markdown Escape Room)

You wake up inside a dark electronics lab. The heavy steel door is locked with a **3-digit keypad**.  
There is no JavaScript here—just your brain, Markdown links, and hidden clues.

* **Rule:** Click a link to inspect the room. Don't peek ahead by scrolling!

[▶ Start the Game](#room-main)

<br><br><br><br><br><br>

---

## <a id="room-main"></a>Room: The Lab Center
You see three things in the dim emergency light:
* A cluttered **Workbench** with a blinking oscilloscope.
* A **Bookshelf** holding dusty physics notebooks.
* The **Locked Steel Door** with a numeric keypad.

**Where do you go?**
* [Inspect the Workbench](#workbench)
* [Check the Bookshelf](#bookshelf)
* [Go to the Locked Door](#door)

<br><br><br><br><br><br>

---

## <a id="workbench"></a>Area: The Workbench
A multimeter, a soldering iron, and a sticky note lie next to a glowing screen showing a sine wave.

<details>
<summary>🔍 Read the sticky note</summary>
<br>
<i>"My favorite resistor is Brown – Black – Orange. Write down the <b>first digit</b> of its value."</i>
</details>

<details>
<summary>💡 Need a hint on the resistor color code?</summary>
<br>
Brown = 1, Black = 0, Orange = 3. The <b>first digit</b> is <b>1</b>.
</details>

<br>

* [Look at the Oscilloscope](#scope)
* [Back to Lab Center](#room-main)

<br><br><br><br><br><br>

---

## <a id="scope"></a>Object: The Oscilloscope
The screen displays **4** complete wave peaks between the vertical markers.
Below it, someone scratched into the desk:

> `Second Digit = (Number of peaks) × 2`

*(No calculator needed—keep that number in mind!)*

* [Back to Workbench](#workbench)
* [Back to Lab Center](#room-main)

<br><br><br><br><br><br>

---

## <a id="bookshelf"></a>Area: The Bookshelf
Most of the books are nailed shut, except one thin red notebook sticking out.

<details>
<summary>📖 Open the red notebook</summary>
<br>
The page is blank except for a single logic puzzle:<br><br>
<i>"I am an odd number. Take away one letter and I become even. What digit am I?"</i>
</details>

<details>
<summary>💡 Stuck on the riddle?</summary>
<br>
<b>S</b>EVEN → remove the 'S' → EVEN. The <b>third digit</b> is <b>7</b>.
</details>

<br>

* [Back to Lab Center](#room-main)

<br><br><br><br><br><br>

---

## <a id="door"></a>Object: The Locked Steel Door
The keypad glows faintly. You need a **3-digit code** in the order:
1. First digit (Workbench sticky note)
2. Second digit (Oscilloscope)
3. Third digit (Bookshelf riddle)

**Try a code:**
* [Enter 1 – 4 – 7](#wrong)
* [Enter 1 – 8 – 7](#escape)
* [Enter 3 – 8 – 7](#wrong)
* [Enter 1 – 8 – 5](#wrong)
* [Go back and check the clues](#room-main)

<br><br><br><br><br><br>

---

## <a id="wrong"></a>❌ Alarm Triggered!
**BEEP! BEEP! BEEP!** The keypad flashes red. That's not the right code.

* [Try the door again](#door)
* [Return to the Lab Center](#room-main)

<br><br><br><br><br><br>

---

## <a id="escape"></a>🎉 You Escaped!
**CLICK!** The magnetic lock releases and the heavy steel door swings open.  
You solved the resistor code (`1`), the oscilloscope math (`4 × 2 = 8`), and the riddle (`7`).

**Code:** `1-8-7`  
**Status:** ✅ Lab Cleared!

* [Play Again from the Start](#room-main)
