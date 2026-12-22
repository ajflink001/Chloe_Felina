Note: Certain things are deliberately unexplained due to not being advised to let the user use and/or interact with them directly.







Accepted **check\_type** inputs as a string or in a list of strings with one or more of the following:



any - Any and all types.



all - This is the same as "any".



every - This is the same as "any".



txt - Text files (.txt)



log - Log files (.log)



bin - Binary files (.bin)



doc - Word Documents (.docx only)



pdf - PDFs (.pdf)



shp - Esri Shapefiles (.shp)



gdb - Esri File Geodatabase (.gdb)



img - Image files (So far, .tif, .tiff, .jpeg, .jpg, .png, .dib, .jp2, .j2k, .jpx, .pcx, .tga, .xbm, .gif, apng, and/or .webp)



alia - Any txt, doc, pdf, shp, gdb, or img entity that could not properly have its information extracted or any file not currently supported to have thorough data extraction.





Note 1: For example, ".txt" and ".TXT" are considered to be the same. So, the casing of a file extension is irrelevant.



Note 2: If certain image files are not being processed or you are unsure what image files your installation of PIL (i.e., pillow) is able to read. For example, Python installations included with certain iterations of ArcGIS Pro may not have support for WebP files.



Note 3: "alia" means "other" in Esperanto.



Note 4: "any", "all", and "every" will be ignored and excluded if **check\_type** parameter is a list/tuple/set instead of a string.





**ChloeAI** (i.e., **ChloeAI.\_\_init\_\_**)



Purpose: Initialization of Chloe\_Felina's "brain".



Parameters:



**database\_location** (*String* or *NoneType*) - This dictates the directory/folder where the database used by Chloe\_Felina will be generated. If this is not specified, it will try to default to the current user's Documents folder. Please note that specific locations on the user's local machine are forbidden from being used and will instead default to the current user's Documents folder if one of such locations is specified.



**database\_name** (*String*) - This will be the name of the database used by Chloe\_Felina. Anything name is acceptable. If a database has already been generated for Chloe\_Felina (and both **database\_location** and **database\_name** together point to it), it will get the necessary data from the pre-existing database instead of initializing a new one. By default "datumbazo" is used as the name of the database. Datumbazo is supposedly "database" in Esperanto.



**maximum\_pixels** (*Integer*) - This parameter only comes into effect if pillow/PIL (i.e., Python Image Library) module is installed/available. It dictates the maximum number of pixels an image is allowed to have before an error is thrown by the module. By default, the value is set to 10 billion pixels.



**allow\_truncating\_images** (*Boolean*) - This parameter only comes into effect if pillow/PIL module is installed/available. This determines if loading of an image file will be truncated if **maximum\_pixels** is exceeded or the file itself is too big. By default, this is False.



**histogram\_ratio\_precision** (*Integer*) - This parameter only comes into effect if pillow/PIL (i.e., Python Image Library) module is installed/available. When acquiring identifying data from image files, this value determines the number of decimal points that are kept for histogram ratio values. In short, higher values result in more "exact" values for histogram ratios while lower ones result in the inverse. By default, the value is 6 and is considered optimal.



**pdf\_max\_declared\_stream\_len** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.maximum\_declared\_stream\_length**. By default, the value is 100\_000\_000.



**pdf\_max\_array\_out\_stream\_len** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.array\_based\_stream\_maximum\_output\_length**. By default, the value is 100\_000\_000.



**pdf\_jbig2\_max\_out\_len** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.jbig2\_maximum\_output\_length**. By default, the value is 75\_000\_000.



**pdf\_lzw\_max\_out\_len** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.lzw\_maximum\_output\_length**. By default, the value is 75\_000\_000.



**pdf\_zlib\_max\_out\_len** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.zlib\_maximum\_output\_length**. By default, the value is 75\_000\_000.



**pdf\_zlib\_recovery\_in\_len** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.zlib\_maximum\_recovery\_input\_length**. By default, the value is 5\_000\_000.



**pdf\_flate\_max\_columns** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.flate\_maximum\_columns**. By default, the value is 250\_000.



**pdf\_flate\_max\_row\_len** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.flate\_maximum\_row\_length**. By default, the value is 4\_000\_000.



**pdf\_run\_len\_max\_out\_len** (*Integer*) - This parameter only comes to effect if pypdf module is installed/available. This changes **pypdf.Configuration.run\_length\_maximum\_output\_length**. By default, the value is 75\_000\_000.



**crintum\_obfuscation** (*Boolean*) - If a database for Chloe\_Felina already exists, it will expect that obfuscation has already been applied to the crintum\_pointer.txt and decode it during the session that Chloe\_Felina is being used. Otherwise, any added entry to crintum\_pointer.txt will be obfuscated via a custom obfuscation algorithm. This is False by default. Set to True if you want a minor amount of security; however, this may result in a slower initialization of **ChloeAI** depending upon how many entries are in crintum\_pointer.txt.



**chloe\_vocalization** (*Boolean*) - This is for an explicitly optional feature of Chloe\_Felina. Upon successfully completing certain functions in the **ChloeAI**, a randomly chosen audio clip of Chloe Link will be played of her either trilling or meowing happily by calling the **playChloeHappy** function. This is False by default.



**use\_audio\_wakeup\_buffer** (*Boolean*) - This parameter only comes into effect if **chloe\_vocalization** is True. This is False by default. This addresses a niche scenario where the user's computer is only using an audio device like plugged in headphones. If no audio is being played or has been played recently, the computer will, for a lack of better phrasing, put audio outputs into a "sleep mode" or "power saving mode". This means when the computer tries to play audio to the headphones it first needs to "wake up"; however, it does not halt anything audio related and will only start playing audio after it "wakes up" resulting in a very small moment where audio is technically playing as far as the machine is concerned but no audio is being outputted. At least, that's what I have come to understand on how this works. For the average users, this will not be an issue. However, if no audio is being played despite **chloe\_vocalization** being True, set this parameter as True. By default, this is False.



**audio\_wakeup\_buffer** (*Integer*) - This parameter only comes into effect if both **chloe\_vocalization** and **use\_audio\_wakeup\_buffer** are True. The value represents milliseconds of playing a silent dummy audio file that is used to "wake up" the audio device(s) from "sleep mode". By default, the value is 10 (i.e., 10 milliseconds.). If the audio is still "muted" or it seems like only part of the audio is being played, try using a higher value.



**allow\_autoclear\_terms** (*Boolean*) - **ChloeAI.clearSearchQueryMemory** will be called to remove the contents of "\_terms\_searched" in the Chloe\_Felina database if it exists upon initializing a pre-existing Chloe\_Felina database. By default, this is False.



**auto\_update\_database** (*Boolean*) - This runs **ChloeAI.updateCFB** upon initializing a Chloe\_Felina database. By default, this is False.



**log\_cfb\_changes** (*Boolean*) - UNIMPLEMENTED. This parameter only comes into effect if **auto\_update\_database** is True. This allows a log file listing source files that have been changed and/or any directories that have been removed. By default, this is False. These log files will be stored in a dedicated folder in the database called "\_change\_logs".



**num\_previous\_logs** (*Integer*) - UNIMPLEMENTED. This parameter only comes into effect if **auto\_update\_database** is True. This dictates the number of logs that are stored for database. By default, this is 32.



**keep\_db\_if\_no\_connection** (*Boolean*) - This requires the win32api (i.e., pywin32) module to be installed for this parameter to come into effect. If while getting data for the directory that a zip file in the database is referencing that the directory cannot be found or connection to it (i.e., the non-local drive) cannot be established, checks for that zip file are skipped and are assumed to be correct due to being unable to be verified. If this parameter is False, being unable to find the referenced directory or connect to the drive that the directory is located within will result in the zip file being deleted and its references removed from the database. By default, this is True. This parameter applies exclusively to referenced directories in the Chloe\_Felina database that are not the main drive (i.e., C Drive in the vast majority of case). This parameter only pertains to **ChloeAI.updateCFB**, not **ChloeAI.\_\_init\_\_** directly.



**clear\_search\_update** (*Boolean*) - This will clear all data cached pertaining **ChloeAI.searchQuery** if the Chloe\_Felina database has any zip files removed or the data in said zip files was changed in any way after running the main portion of **ChloeAI.updateCFB**. By default, this is False.



**updateCFB\_progress\_display** (*Boolean*) - This parameters only comes into effect if tqdm module is installed/available. This allows the display of progress bar for data being processed by Chloe\_Felina and archived if using a terminal / command prompt display if set to True. This will NOT display or work properly in something like the Python IDLE. It will also result in the Chloe\_Felina performing slower than it would otherwise. By default, this is False. This does not pertain to any processes that happen within **ChloeAI.\_\_init\_\_** directly, only **ChloeAI.updateCFB**.



**corrupted\_zip\_check** (*Boolean*) - A check for each zip file in the Chloe\_Felina database will be conducted to see if any are corrupted and remove them from reference and the database if so. By default, this is True. It is wise to set this as False if you want to save the time it takes for **ChloeAI** to initialize.





**ChloeAI.updateCFB**



Purpose: This dynamically checks and updates all zip files stored in the Chloe\_Felina database against the data they reference to determine if things need to be added and/or removed and/or if a directory being referenced no longer exists meaning that a zip file and related data are deleted. This is to ensure that ChloeAI.searchQuery and ChloeAI.findAllDuplicates do not produce redundant or inaccurate results or point to files/entities that no longer exist or have had their contents modified. As of right now, it can only add newly found data and remove redundant data. The portion of the algorithm governing updating zip files if the referenced data has been modified/updated has been removed due to having unresolvable logic errors and resulted in redundant behavior.



Parameters:



**keep\_db\_if\_no\_connection** (*Boolean*) - This requires the win32api (i.e., pywin32) module to be installed for this parameter to come into effect. If while getting data for the directory that a zip file in the database is referencing that the directory cannot be found or connection to it (i.e., the non-local drive) cannot be established, checks for that zip file are skipped and are assumed to be correct due to being unable to be verified. If this parameter is False, being unable to find the referenced directory or connect to the drive that the directory is located within will result in the zip file being deleted and its references removed from the database. By default, this is True. This parameter applies exclusively to referenced directories in the Chloe\_Felina database that are not the main drive, which is C Drive in the vast majority of case.



**clear\_search\_update** (*Boolean*) - This will clear all data cached pertaining **ChloeAI.searchQuery** if the Chloe\_Felina database has any zip files removed or the data in said zip files was changed in any way during the execution of this function. By default, this is False.



**log\_changes** (*Boolean*) - UNIMPLEMENTED. This allows a log file listing source files that have been changed and/or any directories that have been removed to be generated. By default, this is False. These log files will be stored in a dedicated folder in the database called "\_change\_logs".



**num\_previous\_logs** (*Integer*) - UNIMPLEMENTED. This dictates the number of logs that are stored for database. By default, this is 32.



**terminal\_progress\_display** (*Boolean*) - This parameters only comes into effect if tqdm module is installed/available. This allows the display of progress bar for data being processed by Chloe\_Felina and archived if using a terminal / command prompt display if set to True. This will NOT display or work properly in something like the Python IDLE. It will also result in the Chloe\_Felina performing slower than it would otherwise. By default, this is False.





**ChloeAI.clearChangeLogs**



Purpose: This will remove the "\_change\_logs" folder in the database and replace it with an empty folder of the same name.



Parameters:



N/A





**ChloeAI.getNestedDirectoryData**



Purpose: This compiles data from entities (i.e., files and special folders) into the database starting with the specified directory and all folders/directories contained within said specified directory.



Parameters:



**top\_directory\_path** (*String*) - This is the specified full path to the directory the user wants Chloe\_Felina to start with getting data from and will get data from all nested folders/directories as well. An invalid explicit path will result in nothing happening.



**clear\_terms\_searched** (*Boolean*) - See the parameter of the same name for **ChloeAI.getDirectoryData**. This is True by default.



**excluded\_explicit\_path** (*NoneType* or *String* or *Tuple* or *List* or *Set*) - An optional parameter that allows one or more explicitly specified paths to be excluded being archived into a Chloe\_Felina database. By default, this is set as None.



**terminal\_progress\_display** (*Boolean*) - This parameters only comes into effect if tqdm module is installed/available. This allows the display of progress bar for data being processed by Chloe\_Felina and archived if using a terminal / command prompt display if set to True. This will NOT display or work properly in something like the Python IDLE. It will also result in the Chloe\_Felina performing slower than it would otherwise. By default, this is False.





**ChloeAI.getDirectoryData**



Purpose: This compiles data from entities (i.e., files and special folders) into the database from a specified directory.



Parameters:



**reference\_directory** (*String*) - This is the specified full path to the directory the user wants Chloe\_Felina to get data from. An invalid explicit path will result in nothing happening.



**clear\_terms\_searched** (*Boolean*) - This allows the automatic removal of items in the "\_terms\_searched" folder in the Chloe\_Felina database if said folder exists if a new zip file is successfully added to the active Chloe\_Felina database by calling **ChloeAI.clearSearchMemory**. By default, this is True.



**terminal\_progress\_display** (*Boolean*) - This parameters only comes into effect if tqdm module is installed/available. This allows the display of progress bar for data being processed by Chloe\_Felina and archived if using a terminal / command prompt display if set to True. This will NOT display or work properly in something like the Python IDLE. It will also result in the Chloe\_Felina performing slower than it would otherwise. By default, this is False.





**ChloeAI.searchQuery**



Purpose: This is dynamic term searching system that scans the database for matches to an inputted term or phrase and can output the results as an organized Excel, text, or CSV file and/or return a tuple. Search results by default are saved for future searches for faster results as well as shortcutting the need to check the entirety of the database. For example, if "plagioclase" was already searched and the user inputs "plagioclase feldspar" into **ChloeAI.searchQuery**, only the saved results for "plagioclase" will be checked for any instance of "plagioclase feldspar" existing within said search results instead of the whole database. The only downside of this system is that there is no association between plural and singular versions of terms. So, "station" and "stations" are not considered to be the same thing by the system. This downside is only present due to allowing for any specified strings of characters being allowed to be searched for. So, having code in place to connect the search results of "station" with "stations" would be unnecessary. In addition, using the **entity\_names\_only** parameter, it can check only file names instead if one is only looking for a file of a specific name instead of a checking the name and its contents.



Parameters:



**entry\_string** (*String*) - Input text to be searched across the database for instances of existing within files whose information has been archived in the database. Trailing spaces will be removed and multiple consecutive spaces will be simplified to single spaces. Capitalization does not matter. "day" and "Day" will be treated as the same thing. An empty string will result in no search being conducted. This also happens if a string is only 1 character. When comparing the string against the names of entities, any of the following are ignored within the quotations: "\[]+=@#!$%^\&;{}(),".



**check\_type** (*String* or *Tuple* or *List* or *Set*) - This parameter results in slightly different behavior depending upon if a string is inputted or a tuple/list/set is given. If a string is given, it expects "all"/"any"/"every" to check all entity types for the existence of **entry\_string**. If "doc", "pdf", "txt", "shp", "img", "gdb", "alia" is given, only the specified file type of Word Document, PDF, text file, log file, shapefile, image files (i.e., TIFF/TIF, PNG, JPEG/JPG, JPEG 2000, DIB, PCX, TGA, XBM, GIF, WebP, et cetera), file geodatabase, or the name only of other files, respectively, will be checked. If a tuple/list/set is inputted instead, it will expect a combination of the mentioned types to be checked for the presence of **entry\_string**. By default, the string is "any".



**size\_query** (*String* or *NoneType*) - This allows the usage of a custom SQL-like query system that allows the user to specify the size criteria that valid search matches must have in order to be included as part of the output. By default, this is None. If left as None or an invalid query statement is inputted, eliminating valid search matches based upon the size of the referenced file/entity will not be done.

\#######



Size Query Rules and Basic:

\*\*\*

Comparison Operator

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

>= / => | File/Entity must be greater than or equal to the following value.

>       | File/Entity must be greater than the following value.

<= / =< | File/Entity must be less than or equal to the following value.

<       | File/Entity must be less than the following value.

= / ==  | File/Entity must be equal to the following value.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\*\*\*

Logical Operator

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

AND | File/Entity must also comply with the following statement.

OR  | File/Entity can instead comply with the following statement.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Note: AND as well as OR do not need to be capitalized.

\*\*\*

Digital Unit Size

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

bytes/byte/B                                | Technically redundant as having no digital unit size after a numeric value does the same thing.

bit/bits/b                                  | 8 bits equals 1 byte. Anything less than 8 will result in the value being set to 0.

kilobit/kilobits/kb/Kb                      | 1 kb is equivalent to 125 bytes.

kibibit/kibibits/Kib                        | 1 Kib is equivalent to 128 bytes.

kilobyte/kilobytes/KB/kB                    | 1 kB is equivalent to 1,000 bytes.

kibibyte/kibibytes/KiB                      | 1 KiB is equivalent to 1,024 bytes.

megabit/megabits/Mb                         | 1 Mb is equivalent to 125,000 bytes.

mebibit/mebibits/Mib                        | 1 Mib is equivalent to 131,072 bytes.

megabyte/megabytes/MB                       | 1 MB is equivalent to 1,000,000 bytes.

mebibyte/mebibytes/MiB                      | 1 MiB is equivalent to 1,048,576 bytes.

gigabit/gigabits/Gb                         | 1 Gb is equivalent to 125,000,000 bytes.

gibibit/gibibits/Gib                        | 1 Gib is equivalent to 134,217,728 bytes.

gigabyte/gigabytes/GB                       | 1 GB is equivalent to 1,000,000,000 bytes.

gibibyte/gibibytes/GiB                      | 1 GiB is equivalent to 1,073,741,824 bytes.

terabit/terabits/Tb                         | 1 Tb is equivalent to 125,000,000,000 bytes.

tebibit/tebibits/Tib                        | 1 Tib is equivalent to 137,438,953,472 bytes.

terabyte/terabytes/TB                       | 1 TB is equivalent to 1,000,000,000,000 bytes.

tebibyte/tebibytes/TiB                      | 1 TiB is equivalent to 1,099,511,627,776 bytes.

petabit/petabits/Pb                         | 1 Pb is equivalent to 125,000,000,000,000 bytes.

pebibit/pebibits/Pib                        | 1 Pib is equivalent to 140,737,488,355,328 bytes.

petabyte/petabytes/PB                       | 1 PB is equivalent to 1,000,000,000,000,000 bytes.

pebibyte/pebibytes/PiB                      | 1 PiB is equivalent to 1,125,899,906,842,624 bytes.

exabit/exabits/Eb                           | 1 Eb is equivalent to 125,000,000,000,000,000 bytes.

exbibit/exbibits/Eib                        | 1 Eib is equivalent to 144,115,188,075,855,872 bytes.

exabyte/exabytes/EB                         | 1 EB is equivalent to 1,000,000,000,000,000,000 bytes.

exbibyte/exbibytes/EiB                      | 1 EiB is equivalent to 1,152,921,504,606,846,976 bytes.

zettabit/zettabits/Zb                       | 1 Zb is equivalent to 125,000,000,000,000,000,000 bytes.

zebibit/zebibits/Zib                        | 1 Zib is equivalent to 147,573,952,589,676,412,928 bytes.

zettabyte/zettabytes/ZB                     | 1 ZB is equivalent to 1,000,000,000,000,000,000,000 bytes.

zebibyte/zebibytes/ZiB                      | 1 ZiB is equivalent to 1,180,591,620,717,411,303,424 bytes.

yottabit/yottabits/Yb                       | 1 Yb is equivalent to 125,000,000,000,000,000,000,000 bytes.

yobibit/yobibits/Yib                        | 1 Yib is equivalent to 151,115,727,451,828,646,838,272 bytes.

yottabyte/yottabytes/YB                     | 1 YB is equivalent to 1,000,000,000,000,000,000,000,000 bytes.

yobibyte/yobibytes/YiB                      | 1 YiB is equivalent to 1,208,925,819,614,629,174,706,176 bytes.

ronnabit/ronnabits/Rb                       | 1 Rb is equivalent to 125,000,000,000,000,000,000,000,000 bytes.

robibit/robibits/Rib                        | 1 Rib is equivalent to 154,742,504,910,672,534,362,390,528 bytes.

ronnabyte/ronnabytes/RB                     | 1 RB is equivalent to 1,000,000,000,000,000,000,000,000,000 bytes.

robibyte/robibytes/RiB                      | 1 RiB is equivalent to 1,237,940,039,285,380,274,899,124,224 bytes.

quettabit/quettabits/Qb                     | 1 Qb is equivalent to 125,000,000,000,000,000,000,000,000,000 bytes.

qubibit/quebibit/qubibits/quebibits/Qib     | 1 Qib is equivalent to 125,000,000,000,000,000,000,000,000,000 bytes.

quettabyte/quettabytes/QB                   | 1 QB is equivalent to 1,000,000,000,000,000,000,000,000,000,000 bytes.

qubibyte/quebibyte/qubibytes/quebibytes/QiB | 1 QiB is equivalent to 1,267,650,600,228,229,401,496,703,205,376 bytes.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Note: Not including a digital unit size will default to the assumption that the numeric value is in bytes and any non-whole number values will be truncated. Capitalization only matters for abbreviated versions of values such as GiB or Kb. The capitalization for "kilo" (i.e., "k") is the only exception as there is no SI unit prefix that uses "K". Technically, Kelvin uses "K"; however, since temperature is completely irrelevant, "k" or "K" is acceptable for "kilo-" prefixes.



Here is example of acceptable size query:



>= 100 KiB AND < 1 GB OR > 48 AND <= 198 kb



If you understand how SQL works, the same logic applies here with the following distinctions:



* As with the given example, you do not need to type out the same query as: num >= 100 KiB AND num < 1 GB OR num > 48 AND num <= 198 kb.
* Using "()" is not supported unlike SQL.
* Behind the scenes, "100 KiB", "1 GB", and "198 kb" are all converted into what the values would be in bytes.
* Queries that will result in a logic error such as specifying the file/entity must be less than 1,000 bytes and greater than 10,000 bytes will not be processed and will be retreated as an erroneous query.
* Numbers can be followed by a digital unit size.

\#######



**include\_entity\_name** (*Boolean*) - This determines if the name of the files themselves should be considered for being a valid match with **entry\_string**. By default, this is True.



**entity\_names\_only** (*Boolean*) - This makes it so that only the name of files will be checked if it matches **entry\_string** and not both the file names and contents. Instead of the results by default being saved in the "\_terms\_searched" folder, results are saved to the "\_names\_searched" folder in the database. By default, this is False.



**entity\_name\_extension** (*String* or *Tuple* or *List* or *Set*) - This parameter only comes into effect if **entity\_names\_only** is True. This is designates one or more file extensions that are relevant for the output. By default, it is "any". "any", "all", and "every" are not treated as file extension names if a string is given for this parameter; however, for tuples, lists, and sets, they will be treated as potential file extension names.



**return\_tuple** (*Boolean*) - This determines if the function will return a tuple that lists all explicit paths of files in database containing the **entry\_string**. By default, this is False.



**max\_line\_concat** (*Integer*) - This parameter name is shorthand for "maximum number of lines allowed for concatenation". This pertains to Word Document files, text files, and PDFs only. Due to how text can be formatted for these particular files, new lines in text can prevent long entry\_string inputs and/or any input with more than one "word" from correctly determining that a file contains the **entry\_string**. So, by default, it is set so that 3 lines (or less) will be concatenated before trying to determine if entry\_string is present within a file. For example, say if you give the entry string as "fossiliferous limestone". Well, for Word Document files, text files, and/or PDFs, one line ends with "fossilif" and then following line starts with "erous limestone". By concatenating subsequent lines, this oversight will not transpire. Any value inputted that is less than 2 will just set this parameter to 2 upon execution of the **ChloeAI.searchQuery**.



**save\_found\_matches** (*Boolean*) - This allows the storage of individual "words" having their search results being stored in the "\_terms\_searched" folder (with said folder being automatically created if not already existing) for faster look up in the database. For example, if "plagioclase" has already been searched, if "plagioclase" is **entry\_string**, the output will be identical to what is stored. However, continuing with this example, if "plagioclase feldspar" is **entry\_string**, only the results from "plagioclase" will be checked for any instance of "plagioclase feldspar". Although, "feldspar" will not have search results for it only be stored because it is redundant. In addition, if "plagioclase" and "feldspar" already have search results stored, it will only check files that appear in both "plagioclase" and "feldspar" for the presence of "plagioclase feldspar". This is True by default and highly recommended to be kept as True. If **entity\_names\_only** is True, the names of entities containing **entry\_string** will be saved to the "\_names\_checked" folder.



**save\_to\_file** (*Boolean*) - This allows saving the results for files with instances of entry\_string to an organized output file that can be an Excel, CSV, or delineated text/log file depending upon **output\_file\_type**. By default, this is False.



**output\_file\_type** (*String*) - This parameter only comes into effect if **save\_to\_file** is True. This specifies the file type that the results will be saved to. "xlsx"/"excel" will result in an Excel file; "txt"/"text" will result in a delineated text file; "log" will result in a delineated log file; and "csv" will result in a CSV file. If an invalid string is given, it will default to being "excel". By default, it is set as "excel" for an Excel file.



**output\_location** (*String* or *NoneType*) - This parameters only comes into effect if **save\_to\_file** is True. This specifies the location on the computer where the output results file will be saved to. If nothing is given or the specified location does not exist, it will default to the current user's Documents folder. By default, this is None.



**output\_name** (*String* or *NoneType*) - This parameter only comes into effect if **save\_to\_file** is True. This allows the output results file to have a specified name. If a file of the same name already exists in output\_location or the same **output\_file\_type**, a random string of characters will be appended to the end of the inputted output\_name to not overwrite any pre-existing file unless **overwriteOutput** is True. If nothing is given, it will generate a templated name for the output file. Unaccepted characters for file names file automatically be removed. By default, this is None.



**overwriteOutput** (*Boolean*) - This parameter only comes into effect if **save\_to\_file** is True. If True, if a pre-existing Excel file, text file, or CSV file already exists at the specified **output\_location**, it will be overwritten. By default, this is False.



**csv\_field\_size\_limit** (*Integer*) - This parameter only comes into effect if **output\_file\_type** is "csv" and **save\_to\_file** is True. This corresponds to **csv.field\_size\_limit** controlling the number of fields (or columns) may be present in a csv file. By default, this is 131\_072.



**csv\_delimiter** (*String*) - This parameter only comes into effect if **output\_file\_type** is "csv" and **save\_to\_file** is True. This corresponds to the "delimiter" parameter for csv.writer, which dictates what character will be used to separate items in each row. By default, this is ",".



**overwrite\_saved\_found\_matches** (*Boolean*) - This parameter only comes into effect if **save\_found\_matches** is True. Instead of the corresponding search result text file being used from "\_terms\_searched", said corresponding file will be overwritten if it exists. By default, this is False.



**terminal\_progress\_display** (*Boolean*) - This parameters only comes into effect if tqdm module is installed/available. This allows the display of progress bar for data being processed by Chloe\_Felina and archived if using a terminal / command prompt display if set to True. This will NOT display or work properly in something like the Python IDLE. It will also result in the Chloe\_Felina performing slower than it would otherwise. By default, this is False.



**force\_file\_generation** (*Boolean*) - This parameter only comes into effect if **overwriteOutput** is True. If, for whatever reason, Chloe\_Felina cannot remove the file it is supposed to be ovewritting as well as there already being files of a different output format unable to be used because they already exist at the **output\_location**, a new output file will be generated instead of overwritting the pre-existing one appending a random string of 8 characters to the end of the name. If False and no alternative output file format can be used, no output file will be generated.



**input\_to\_continue** (*Boolean*) - This parameter only comes into effect if **overwriteOutput** is True. If a different file format is used due to being unable to overwrite a pre-existing file for whatever reason, The user will be prompted to hit ENTER/RETURN on one's keyboard in order to allow Chloe\_Felina to continue its execution. This is to allow the user to explicitly know that an alternative output file had be generated instead of the designated one. By default, this is False.



**grace\_timer** (*Integer*) - This parameter only comes into effect if **overwriteOutput** is True. This determines in seconds the amount of time the user is granted to close the program/application that is preventing the designated output file from being overwritten. By default, this is 120.





**ChloeAI.clearSearchMemory**



Purpose: This will remove the "\_terms\_searched" folder that is used by **ChloeAI.searchQuery** in the database and replace it with an empty folder of the same name.



Parameters:



N/A





**ChloeAI.findAllDuplicates**



Purpose: This checks the Chloe\_Felina database for any items that are duplicates (or potential duplicates) of each other with the option to output the findings as a returned tuple and/or an organized Excel, CSV, log, or text file. This helps the user see which files are potentially redundant.



Parameters:



**include\_other\_entities** (*Boolean*) - This parameter does a baseline process of attempting to find duplicates among file/entity types not covered as of yet for thorough data extraction. These are anything listed in a text file called "alia\_dosieroj" within the zip files in the Chloe\_Felina database that reference directories. Contextually and likely, not all zip files will contain this text file. By default, this is False.



**return\_tuple** (*Boolean*) - This allows the returning of a nested tuple of items in the Chloe\_Felina database found to be (potential) duplicates of each other where items within a given sub-tuple within the tuple are all considered to be duplicates of each other. By default, this is False.



**save\_to\_file** (*Boolean*) - This outputs the found (potential) duplicates into an organized Excel, CSV, or delineated text/log file depending upon **output\_file\_type**. If no duplicates were found, a file will not be generated. By default, this is False.



**output\_file\_type** (*String*) - This parameter only comes into effect if **save\_to\_file** is True. This specifies the file type that the results will be saved to. "xlsx"/"excel" will result in an Excel file; "txt"/"text" will result in a delineated text file; "log" will result in a delineated log file; and "csv" will result in a CSV file. If an invalid string is given, it will default to being "excel". By default, it is set as "excel" for an Excel file.



**output\_location** (*String* or *NoneType*) - This parameter only comes into effect if **save\_to\_file** is True. This specifies the directory/folder where the outputted found duplicates of the file type specified by **output\_file\_type** will be generated. If the specified location does not exist, it will default to the current user's Documents folder. By default, this is None.



**output\_name** (*String* or *NoneType*) - This parameter only comes into effect if **save\_to\_file** is True. This designates what the name of the output file, minus the extension suffix, will be when generated. Unaccepted characters for file names will automatically be removed. By default, this is None.



**overwriteOutput** (*Boolean*) - This parameter only comes into effect if **save\_to\_file** is True. This allows the overwriting of any pre-existing file of the same name and file extension at the designated **output\_location** (or the current user's Documents folder) to be overwritten. If False and a file of the same name and file extension is found in the **output\_location** (or the current user's Documents folder), a random string of characters will be appended to the output file's name. By default, this is False.



**csv\_field\_size\_limit** (*Integer*) - This parameter only comes into effect if **output\_file\_type** is "csv" and **save\_to\_file** is True. This corresponds to **csv.field\_size\_limit** controlling the number of fields (or columns) may be present in a csv file. By default, this is 131\_072.



**csv\_delimiter** (*String*) - This parameter only comes into effect if **output\_file\_type** is "csv" and **save\_to\_file** is True. This corresponds to the "delimiter" parameter for csv.writer, which dictates what character will be used to separate items in each row. By default, this is ",".



**overwrite\_saved\_found\_matches** (*Boolean*) - This parameter only comes into effect if **save\_found\_matches** is True. Instead of the corresponding search result text file being used from "\_terms\_searched", said corresponding file will be overwritten if it exists. By default, this is False.



**terminal\_progress\_display** (*Boolean*) - This parameters only comes into effect if tqdm module is installed/available. This allows the display of progress bar for data being processed by Chloe\_Felina and archived if using a terminal / command prompt display if set to True. This will NOT display or work properly in something like the Python IDLE. It will also result in the Chloe\_Felina performing slower than it would otherwise. By default, this is False.



**force\_file\_generation** (*Boolean*) - This parameter only comes into effect if **overwriteOutput** is True. If, for whatever reason, Chloe\_Felina cannot remove the file it is supposed to be ovewritting as well as there already being files of a different output format unable to be used because they already exist at the **output\_location**, a new output file will be generated instead of overwritting the pre-existing one appending a random string of 8 characters to the end of the name. If False and no alternative output file format can be used, no output file will be generated.



**input\_to\_continue** (*Boolean*) - This parameter only comes into effect if **overwriteOutput** is True. If a different file format is used due to being unable to overwrite a pre-existing file for whatever reason, The user will be prompted to hit ENTER/RETURN on one's keyboard in order to allow Chloe\_Felina to continue its execution. This is to allow the user to explicitly know that an alternative output file had be generated instead of the designated one. By default, this is False.



**grace\_timer** (*Integer*) - This parameter only comes into effect if **overwriteOutput** is True. This determines in seconds the amount of time the user is granted to close the program/application that is preventing the designated output file from being overwritten. By default, this is 120.







**ChloeAI.getTotalRefSize**



Purpose: This outputs the total size of the files/entities that are being referenced in the database as a floating point or integer.



**check\_type** (*String* or *Tuple* or *List* or *Set*) - This parameter results in slightly different behavior depending upon if a string is inputted or a tuple/list/set is given. If a string is given, it expects "all"/"any"/"every" to check all entity types for the existence of **entry\_string**. If "doc", "log", "pdf", "txt", "bin", "shp", "img", "gdb", "alia" is given, only the specified file type of Word Document, log file, PDF, text file, binary file, shapefile, image files (i.e., TIFF/TIF, PNG, JPEG/JPG, JPEG 2000, DIB, PCX, TGA, XBM, GIF, WebP, et cetera), file geodatabase, or the name only of other files, respectively, will be checked. If a tuple/list/set is inputted instead, it will expect a combination of the mentioned types to be checked. By default, the string is "any".



**include\_other\_entities** (*Boolean*) - When True, the size of referenced files/entities that could not have in-depth information extracted (i.e., currently unsupported file/entity types) are included in the calculated total size of the files/entities that are being referenced in the database. By default, this is False.



**digi\_info\_unit** (*String*) - This dictates what the outputted value is in reference to in terms of units. For example, "kilobyte" will result in the total bytes size being converted into kilobytes. By default, the string is "bytes". This parameter is case-sensitive if the string is less than 4 characters.



\*\*\*



The following are accepted inputs for digi\_info\_unit. If anything else is inputted, it will default to "bytes".



byte/bytes/B (Technically, unused, since anything other than the proceeding will be ignored and treated as if "bytes" was given)



"bit"/"bits"/"b"



"kilobyte"/"kilobytes"/"kB"



"kibibyte"/"kibibytes"/"KiB"



"megabyte"/"megabytes"/"MB"



"mebibyte"/"mebibytes"/"MiB"



"gigabyte"/"gigabytes"/"GB"



"gibibyte"/"gibibytes"/"GiB"



"terabyte"/"terabytes"/"TB"



"tebibyte"/"tebibytes"/"TiB"



"exabyte"/"exabytes"/"EB"



"exbibyte"/"exbibytes"/"EiB"



"zettabyte"/"zettabytes"/"ZB"



"zebibyte"/"zebibytes"/"ZiB"



"yottabyte"/"yottabytes"/"YB"



"yobibyte"/"yobibytes"/"YiB"



"ronnabyte"/"ronnabytes"/"RB"



"robibyte"/"robibytes"/"RiB"



"quettabyte"/"quettabytes"/"QB"



"quebibyte"/"quebibytes"/"qubibyte"/"qubibytes"/"QiB"



"kilobit"/"kilobits"/"kb"



"kibibit"/"kibibits"/"Kib"



"megabit"/"megabits"/"Mb"



"mebibit"/"mebibits"/"Mib"



"gigabit"/"gigabits"/"Gb"



"gibibit"/"gibibits"/"Gib"



"terabit"/"terabits"/"Tb"



"tebibit"/"tebibits"/"Tib"



"petabit"/"petabits"/"Pb"



"pebibit"/"pebibits"/"Pib"



"exabit"/"exabits"/"Eb"



"exbibit"/"exbibits"/"Eib"



"zettabit"/"zettabits"/"Zb"



"zebibit"/"zebibits"/"Zib"



"yottabit"/"yottabits"/"Yb"



"yobibit"/"yobibits"/"Yib"



"ronnabit"/"ronnabits"/"Rb"



"robibit"/"robibits"/"Rib"



"quettabit"/"quettabits"/"Qb"



"quebibit"/"quebibits"/"qubibit"/"qubibits"/"Qib"



\*\*\*



**return\_integer** (*Boolean*) - This parameter makes both **rounding** and **relevant\_decimals** irrelevant and inputs for said two parameters will not affect the output. This effectively truncates the output to a whole number by converting the floating point value into an integer value. In other words, for example, both 1.101 and 1.999 would be converted to 1. By default, this is False.



**rounding** (*Boolean*) - This parameter is directly related to **relevant\_decimals**. If **return\_integer** is False, the returned value will be a floating point value rounded to the number of decimal places indicated by **relevant\_decimals**. If False, the outputted floating point value, assuming **return\_integer** is False, will not be rounded. By default, this is False.



**relevant\_decimals** (*Integer*) - This parameter only comes into effect if **rounding** is True and **return\_integer** is False. This rounds the value to be outputted by the number of decimal places based on the value given for this parameter. By default, this is 8.



**terminal\_progress\_display** (*Boolean*) - This parameters only comes into effect if tqdm module is installed/available. This allows the display of progress bar for data being processed by Chloe\_Felina and archived if using a terminal / command prompt display if set to True. This will NOT display or work properly in something like the Python IDLE. It will also result in the Chloe\_Felina performing slower than it would otherwise. By default, this is False.







**ChloeAI.getTotalRefNum**



Purpose: This simply outputs an integer value of the number of items with referential data in the database as an integer.



**check\_type** (*String* or *Tuple* or *List* or *Set*) - This parameter results in slightly different behavior depending upon if a string is inputted or a tuple/list/set is given. If a string is given, it expects "all"/"any"/"every" to check all entity types for the existence of **entry\_string**. If "doc", "log", "pdf", "txt", "bin", "shp", "img", "gdb", "alia" is given, only the specified file type of Word Document, log file, PDF, text file, binary file, shapefile, image files (i.e., TIFF/TIF, PNG, JPEG/JPG, JPEG 2000, DIB, PCX, TGA, XBM, GIF, WebP, et cetera), file geodatabase, or the name only of other files, respectively, will be checked. If a tuple/list/set is inputted instead, it will expect a combination of the mentioned types to be checked. By default, the string is "any".



**size\_query** (*String* or *NoneType*) - This allows the usage of a custom SQL-like query system that allows the user to specify the size criteria that items must meet to be counted towards the total. By default, this is None. If left as None or an invalid query statement is inputted, eliminating valid search matches based upon the size of the referenced file/entity will not be done. See **size\_query** in **ChloeAI.searchQuery** for more information.



**include\_other\_entities** (*Boolean*) - When True, the referenced files/entities that could not have in-depth information extracted (i.e., currently unsupported file/entity types) are included in the number of the files/entities that are being referenced in the database. By default, this is False.



**terminal\_progress\_display** (*Boolean*) - This parameters only comes into effect if tqdm module is installed/available. This allows the display of progress bar for data being processed by Chloe\_Felina and archived if using a terminal / command prompt display if set to True. This will NOT display or work properly in something like the Python IDLE. It will also result in the Chloe\_Felina performing slower than it would otherwise. By default, this is False.

