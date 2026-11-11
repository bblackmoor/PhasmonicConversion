---
modified: 2026-11-10T08:01:19-05:00
---
# Installing Hero Designer for The Phasmonic Conversion
## Windows setup guide

These instructions use a directory named **Hero Designer** inside your Windows **Documents** directory. You may use another location, including Dropbox, but use that same location throughout the setup.

Hero Designer requires a desktop or laptop operating system and a full installation of Java SE 8 or later. The Phasmonic files customize Hero Designer; they do not include the application.

## 1. Install Java

1. Visit the [official Java download page](https://www.java.com/en/download/manual.jsp).
2. For a typical Windows 11 or 64-bit Windows 10 computer, download the **Windows Offline (64-bit)** package.
3. Run the downloaded installer and follow its instructions.

If you already have a working installation of Java SE 8 or later, you can use it.

## 2. Install Hero Designer

1. Purchase and download [Hero Designer from Hero Games](https://www.herogames.com/store/product/1-hero-designer/).
2. In File Explorer, open **Documents** and create a directory named **Hero Designer**.
3. Right-click the downloaded Hero Designer ZIP file and select **Extract All**.
4. Extract the application files into your new **Hero Designer** directory. If extraction creates an extra enclosing directory, move its contents so that **HD6.jar** is directly inside **Hero Designer**.
5. Keep all the supplied application files together. Double-click **HD6.jar** to start Hero Designer.

Extract the ZIP before running the application. Keep **HD6.jar** intact; you do not need to extract the contents of the JAR file.

Use a location where your Windows account can save files, such as Documents. Avoid installing Hero Designer under **Program Files**, where Windows can prevent it from saving its settings.

## 3. Create a desktop shortcut

Create a shortcut that runs Java directly:

1. Find **javaw.exe** inside your Java installation's **bin** directory. Common installation locations include **C:\Program Files\Java** and **C:\Program Files\Eclipse Adoptium**. The exact directory depends on your Java installation.
2. Hold **Shift**, right-click **javaw.exe**, and select **Copy as path**.
3. Right-click an empty area of your desktop and select **New → Shortcut**.
4. In the location box, paste the copied path, then add a space, **-jar**, another space, and the full path to **HD6.jar** in quotation marks.

For example, if these are the actual locations on your computer:

~~~text
"C:\Program Files\Java\jre1.8.0_XXX\bin\javaw.exe" -jar "C:\Users\YourName\Documents\Hero Designer\HD6.jar"
~~~

Replace both example paths with your real paths. **XXX** and **YourName** are placeholders.

5. Click **Next**, name the shortcut **Hero Designer**, and click **Finish**.
6. Right-click the new shortcut and select **Properties**.
7. Set **Start in** to the directory containing **HD6.jar**, for example:

~~~text
"C:\Users\YourName\Documents\Hero Designer"
~~~

8. Click **OK**, then test the shortcut.

If a later Java update removes the Java directory used by this shortcut, update its target to the new **javaw.exe** location.

## 4. Install the Phasmonic files

Close Hero Designer before copying or replacing template files.

Inside your **Hero Designer** directory, create the following directories if they do not already exist:

| directory | Contents |
| --- | --- |
| templates | Character rules templates, including the three Phasmonic **.hdt** files |
| characters | Your saved **.hdc** characters and any supplied sample characters |
| export templates | **.hde** files used to produce character sheets |
| campaign rules | Separate campaign rules files, if your GM supplies any |

Copy these three files from the Phasmonic package into the **templates** directory:

- **Phasmonic-Base.hdt**
- **Phasmonic-Heroic.hdt**
- **Phasmonic-Superheroic.hdt**

**Keep all three files together, with their original filenames.** Heroic and Superheroic both load shared rules from **Phasmonic-Base.hdt**.

You do not need to copy or extract Hero Designer's built-in **Main.hdt**. The Phasmonic Base template extends that built-in fifth-edition template.

Copy any supplied **.hdc** sample characters into **characters**. Put **.hde** export formats into **export templates**. An **.hdt.bak** file is a backup, not an active template.

The **campaign rules** directory may remain empty. The three Phasmonic **.hdt** files belong in **templates**, including the Heroic and Superheroic variants.

No plugins directory or plugin installation is required for these templates.

## 5. Configure Hero Designer's directories

Start Hero Designer. Open **Preferences** and select the **System** tab.

Use the **Browse…** button beside each setting to select the corresponding directory:

| Setting in Preferences | directory to select |
| --- | --- |
| Character template directory | Documents\Hero Designer\templates |
| Default Campaign Rules directory | Documents\Hero Designer\campaign rules |
| Default Export Template directory | Documents\Hero Designer\export templates |

These paths are examples relative to your Documents directory. Browse to the directories you actually created.

For **Refresh character template from file during load?**, select **Prompt**. This lets Hero Designer ask before applying a changed template when you reopen a character. Leave **Refresh campaign rules from file during load?** at **Prompt** as well.

The **Default Heroic Export Format** and **Default Superheroic Export Format** settings select individual export files, rather than directories. Leave them blank unless your GM supplies an export format to use.

Click **Done**.

Setting the character template directory tells Hero Designer where to find templates. You must still select the appropriate Phasmonic template when creating a character.

Choose your **characters** directory when you save a character.

## 6. Create a Phasmonic character

1. Choose **File → New Character → Custom/Non-Standard Rules → Choose File**.
2. Open your **templates** directory and select the file specified by your GM:

| Campaign | Template |
| --- | --- |
| Heroic | Phasmonic-Heroic.hdt |
| Superheroic | Phasmonic-Superheroic.hdt |

Do not select **Phasmonic-Base.hdt** as your normal starting template.

3. Check that a new character starts with Strength, Dexterity, Toughness, Mind, and Presence at **10**, Defense at **2**, and Stamina at **20**.
4. Save the character as an **.hdc** file in your **characters** directory.
5. Close and reopen the saved character to confirm that it loads without a missing-template error.

To open a supplied character, use **File → Open** and select its **.hdc** file.

Enable both **Hero System Fifth Edition Rule Book** and **The Phasmonic Conversion**
in Hero Designer's source selection settings. This selection applies across
characters in that installation; it is not a separate purchase or setting for
each character. The supplied application preferences enable both sources.

The Phasmonic templates inherit the built-in fifth-edition rules, but template
inheritance and source filtering are separate. Keep both sources enabled to
display inherited fifth-edition entries and all Phasmonic entries.

The Phasmonic source includes 5-point broad-category Combat Skill Levels,
5-point Mental Combat Levels, and Movement Skill Levels at 2 points per level
for one movement mode or 3 points per level for all modes. You do not need to
enable **The Ultimate Skill** or **Fantasy Hero** to access these options.
They also carry the **Hero System Fifth Edition Rule Book** source tag so they
remain visible with that standard source enabled. Enabling an entire supplement
can also display abilities outside the Phasmonic rules.

## 7. Updates and character sheets

Before installing updated Phasmonic templates, back up your characters and the existing three template files. Close Hero Designer, then replace all three templates together.

When Hero Designer asks whether to refresh a character's template, accept if you intend to apply the updated rules. Check the character's values and point total before saving.

An **.hdc** file is the editable character. An **.hde** file controls how a character is exported for viewing or printing. Changing an export format does not change the character's rules.

**Current support status:** The Phasmonic templates remain a work in progress. The supplied reference export formats are not completed Phasmonic character sheets. Check character calculations against the conversion rules and your GM's instructions.

## Troubleshooting

| Problem | What to check |
| --- | --- |
| HD6.jar opens as an archive or does not launch | Use the direct Java shortcut in section 3. Confirm that its javaw.exe and HD6.jar paths exist. |
| Hero Designer cannot save settings or characters | Run it from a writable directory such as Documents. |
| Hero Designer reports “Version 1 Template Detected” | Check the exact template directory selected in Preferences → System. Replace all three Phasmonic templates there with the current files, then explicitly select the updated Heroic or Superheroic template through Current Character → Change Current Template. All three current files declare version 2.0. If the warning remains, retain the selected files and trace.log for diagnosis. |
| A Phasmonic template cannot find its parent | Keep all three .hdt files together in templates and retain their original filenames. |
| A new character uses standard HERO characteristics | Select the Heroic or Superheroic Phasmonic template explicitly; setting the directory alone does not apply it. |
| The file chooser does not show the expected file | Use .hdt files when choosing a character template, .hdc files when opening a character, and .hde files when choosing an export format. |
| An exported sheet shows standard HERO labels | Use a Phasmonic-specific export format when one is supplied; the reference exports are not finished conversion sheets. |

## References

- [Hero Designer requirements and purchase](https://www.herogames.com/store/product/1-hero-designer/)
- [Java download](https://www.java.com/en/download/manual.jsp)
- [Official Java installation instructions](https://www.java.com/en/download/help/windows_offline_download.html)
- [Phasmonic Hero Designer support notes](https://github.com/bblackmoor/PhasmonicConversion/blob/main/HeroDesigner/README.md) — repository access may be required.

