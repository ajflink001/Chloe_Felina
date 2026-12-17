# Chloe_Felina
Chloe_Felina can be roughly classified as a hybrid of a rule-based expert system and data-driven inference engine.

***

_**Dynamic Search Query System**_

This refers to an algorithm that can behave drastically different depending upon the parameters set, attempts to account for various scenarios to address outliers that normally would not be caught when scanning through text for matching strings, ignores case sensitivity, ignore distinguishing between non-alphanumeric characters, and has a system in place to cache previous searches in order to accelerate future searches involving previous searched terms. For example, if "ocean" was previously searched and the current search term is "atlantic ocean", instead of checking through the database entirely, the list of previously found matches is pulled and only those are checked for matching instances of "atlantic ocean". The only downside of this is that words considered to be vocabulary forms of each other are treated as separate things. For example, "time", "times", "timed", "timing", and "timings" are treated as separate words by the Dynamic Search Query System.

_**In-Depth Streamlined Duplicate Finding System**_

This refers to an algorithm that checks a database for information on files determined as unique such as text and images with files of the same "grouping" as each other for potential duplicates with very high confidence excluding extreme outliers (such as black-and-white or grayscale image files with the same ratio of histogram values). What information is used to compare files against each other is contextual to the file grouping itself. For example, the number of histogram values and the specific histogram ratio values are used to determine if images are duplicates of each other; PDFs and Word Documents have the extracted information of images and/or text compared against each other (but PDFs and Word Documents are not compared against each other themselves); and text files simply have the number of lines used and text itself compared against each other. The reason for comparisons not being made between image files and PDFs, for example, is the fundamental difference between the files themselves. Even though technically an image file can be converted into a PDF file and vice versa meaning that a PDF and image file could be duplicates of each other, cross "grouping" comparisons are avoided due to how overly complicated such comparisons can be. In addition, the goal of the In-Depth Streamlined Duplicate Finding System is to see if two files are merely of the same thing fundamentally and practically, not if, for example, an instance of image file exists one-to-one within a Word Document or PDF, or a Word Document is the same thing as a given PDF in terms of contents.

***

Chloe_Felina has been designed with the philosophy of being able to function fully offline and work on any computer with Windows OS installed on it as well as acting as a virtual helper/assistant. It is not as feature-rich as I desire it to be. Currently, the Dynamic Term Search Query System and the In-Depth Streamlined Duplicate Finding System are the only things fully implemented.

Note: It is highly recommended to use the latest release version of Chloe_Felina as earlier versions will contain oversights and/or missing features and fixes.

***

While Windows has a built-in feature for File Explorer that allows you to search file and folder names as well as their contents including metadata, you have to search within multiple folders to find what you are looking for or have it search the entirety of a drive, which tends to be slow, the Dynamic Term Search Query System is a lot faster and easier to use as it only requires Chloe_Felina gathering data on a specified directory and/or nested directories for it to search for the existence of a term and then quickly check the database for any entities that have that term present. In addition, once a term has been searched, if the term is searched again or any future searches contain it, it will refer to the saved search results and use only those search results to check for the presence of the term. For example, say you inputted "plagioclase" as a search term and got the results for it. The entities found to have that term present will be saved for future reference. If you then inputted "plagioclase feldspar" as a search, instead of checking the entirety of Chloe_Felina's database, it will note that "plagioclase" has already had its results determined and check for all the entities that have "plagioclase" in them for "plagioclase feldspar" allowing the execution time for finding entities that have the term to be cut to a fraction of what it would be if the entire database was checked. It will not search for "plagioclase" and "feldspar" separately. In addition, capitalization is ignored when conducting searches. You can turn off/disable this "terms searched caching" feature; however, it is extremely recommended that you leave it enabled by default. There is also the option to search file names only instead of checking the contents of files as well.

A more practical use case for searchQuery would be the following example. Say you are wanting to find that document of that thesis paper you worked on for college cannot remember what it is called but do remember some keywords of what the thesis paper entailed. Also, you know that it is located somewhere in your Documents folder but you don't know where as it is a cluttered mess of random files and folders. With Chloe_Felina, all you'd need to do, for example, is:

```python
from chloeFelina import cat

felia = cat.ChloeAI()
felia.getNestedDirectoryData("C:/Users/YOURUSERNAME/Documents")
felia.searchQuery("thesis",save_results_to_file=True,output_name="FindMyThesisPaper")
```

In order to properly utilize Chloe_Felina, you must first initialize the database by:

```python
from chloeFelina import cat

felia = cat.CholeAI()
```

Having _ChloeAI_ without parameters will automatically create a database folder in the current user's Documents folder called "datenaro". If you want to specify where database will be and/or the name, you can input them in parameters.

```python
from chloeFelina import cat

felia = cat.ChloeAI(database_location="explict/path/to/directory", database_name="Custom Name Here")
```

***

The In-Depth Streamlined Duplicate Finding System is just a fancy way of saying a complex and dynamic algorithm that can very quickly find potential duplicate files/entities if the data is already within the Chloe_Felina database that the user has generated. The reason "potential" is stressed for duplicates being found is that, despite efforts to minimize false positives as much as possible, there are still some extreme and niche scenarios where false positives will be produced, especially with image files since aside from applying more storage and resource straining methodologies black-and-white and/or grayscale image files run a high risk of producing false positives. Without getting into the minute details, despite what the code may look like at first glance, the process is very straightforward. Essentially, entities/files are grouped together based upon their type and the number of lines that the data extracted from them contains are used to prevent completely redundant comparisons between files/entities. A text file with 25 lines will never end up being a duplicate of another text file with 26 lines. In addition, the number of times files within the Chloe_Felina database are accessed are minimized as much as possible to fully reduce execution time as well as skipping doing comparisons to files/entities that have already been matched with other files/entities.

***

It is extremely recommended to install the following modules via pip to get the most out of Chloe_Felina:


|Module|Usage in Chloe_Felina|
|-----:|-----------|
|pillow|handles image files|
|openpyxl|allows creating outputs as Excel files|
|python-docx|handles Word files, specifically .docx|
|docx2python|mainly helps with better reading .docx files|
|pypdf|handles PDFs|
|pywin32|required to utilize full functionality of _chloeFelina.cat.ChloeAI.updateCFB_|
|tqdm|optional display of progress for certain things|

***

```
pip install pillow openpyxl python-docx docx2python pypdf pywin32 tqdm
```

**Note**: The only version requirements for these modules and their dependencies are compatibility with CPython 3.11+.

In order to apply and/or check for updates to the prior listed modules, use the following command for pip:

```
pip install pillow openpyxl python-docx docx2python pypdf pywin32 tqdm --upgrade
```

In order to better understand how to utilize Chloe_Felina, please read and consult the Parameters_Guide.md file included with Chloe_Felina.

***

Made in loving dedication and memory to my precious feline pet, friend, and family member: Chloe Link.

![alt text](https://github.com/ajflink001/Chloe_Felina/blob/main/chloeFelina/C02A98C0-53E0-4B02-B376-D47EA41D2232_1_105_c.jpeg?raw=True)
