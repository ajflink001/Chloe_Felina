# Python 3.11+ (Official CPython Build) are recommended. Using the latest and
# stable version of Python 3 will result in the best performance and behavior
# of Chloe Felina.
# This has been designed specifically for Windows 10/11. Although, it may work
# on older versions of Windows if Python 3.11 or later are supported/usable on
# said iteration/version of Windows.
# Behavior with builds of Python at are thread-free have not had thorough
# testing done; however, there should be no abnormal behavior resulting from
# using such builds of Python.

# Made in loving dedication and memory to my precious feline pet, friend, and
# family member: Chloe Link.

# TQDM
tqdm_imported = True
try:
    from tqdm import tqdm
    from os import system
    sys_clear = lambda : system('cls')
except ImportError:
    tqdm_imported = False
except ModuleNotFoundError:
    tqdm_imported = False

import logging

def forceLoggingERRORLevel(module_name : str) -> None:

    try:
        logger = logging.getLogger(module_name)
        logger.setLevel(logging.ERROR)
    except Exception:
        pass

    return None

# Installed Python Modules
# ArcPy
# If you don't access to ArcPy via ArcGIS Pro, don't worry, unless you work
# with Esri file geodatabases or shapefiles, you don't need it.
arcpy_imported = True
try: import arcpy
except ImportError: arcpy_imported = False
except ModuleNotFoundError: arcpy_imported = False
except RuntimeError: arcpy_imported = False
# PyPDF
pypdf_imported = True
try:
    from pypdf import PdfReader
    from pypdf import Configuration as pypdf_config
    forceLoggingERRORLevel("pypdf")
except ImportError:
    pypdf_imported = False
except ModuleNotFoundError:
    pypdf_imported = False
# Python Image Library (PIL)
pil_imported = True
try:
    from PIL import Image,ImageFile
    forceLoggingERRORLevel("PIL")
except ImportError:
    pil_imported = False
except ModuleNotFoundError:
    pil_imported = False
# docx
docx_imported = True
try:
    from docx import Document
    forceLoggingERRORLevel("docx")
except ImportError:
    docx_imported = False
except ModuleNotFoundError:
    docx_imported = False
# docx2
docx2_imported = True
try:
    from docx2python import docx2python as docx2
    forceLoggingERRORLevel("docx2")
except ImportError:
    docx2_imported = False
except ModuleNotFoundError:
    docx2_imported = False
# geojson
geojson_imported = True
try:
    import geojson
    forceLoggingERRORLevel("geojson")
except ImportError:
    geojson_imported = False
except ModuleNotFoundError:
    geojson_imported = False
# pywin32
win32api_imported = True
try: from win32api import GetLogicalDriveStrings
except ImportError: win32api_imported = False
except ModuleNotFoundError: win32api_imported = False
# openpyxl
openpyxl_imported = True
try:
    from openpyxl import Workbook,load_workbook
    forceLoggingERRORLevel("openpyxl")
except ImportError:
    openpyxl_imported = False
except ModuleNotFoundError:
    openpyxl_imported = False

# Built-In Python Modules
import csv,warnings,hashlib,re
from os import walk as walker
from os import listdir,mkdir,chdir,getcwd,remove,chmod,rename
from os.path import exists,isfile,isdir
from locale import setlocale,LC_ALL
from zipfile import ZipFile,ZIP_DEFLATED
from shutil import rmtree
from string import ascii_letters,digits
from stat import S_IRWXU
from decimal import Decimal,localcontext
from array import array
from pathlib import Path
from winsound import PlaySound,SND_FILENAME
from secrets import choice
from string import printable
from datetime import datetime

# Custom Python Modules
from chloeFelina.purr import isQueryMatchKether,isQueryMatchDaath,isQueryMatchChochmah,isQueryMatchHessed,isQueryMatchYesod,isQueryMatchHod,isQueryMatchGewurah,forcedTxtFileWrite,decodeZipTxtLine,getTxtFileLines,fileNameFixer,metaStr,antinoise_list
from chloeFelina.meow import randstr,createCopy,getSizeOfItem,unc_path,getBaselineMetadata,getCreatedDate,getModifiedDate,genSearchQueryResultFile,forbidden_dirs,backupGen,genDuplicateFinderResultFile
from chloeFelina.hairball import getSizeQueryTuple
from chloeFelina.paxium import encrypt as pax_encrypt
from chloeFelina.paxium import decrypt as pax_decrypt
from chloeFelina import _audio_file_pointer

# This attempts to stop logging messages from installed modules from displaying.
# However, depending on how said modules handle logging, logging messages may
# still end up being displayed for users.
if logging.root.manager.disable != 50:
    root = logging.getLogger()
    for h in tuple(root.handlers):
        root.removeHandler(h)
    root.propagate = False
    try:
        logging.disable(logging.CRITICAL)
    except Exception:
        try:
            logging.disable(logging.FATAL)
        except Exception:
            pass

warnings.simplefilter("ignore")

temp_path = _audio_file_pointer.__file__.replace("\\","/")

_chloe_voice_path = "%s/Chloe_True_Voice" % temp_path[:temp_path.rfind('/')]

del temp_path

def md5_checksum(fname : str) -> str:
    hash_md5 = hashlib.md5()
    with open(fname, 'rb') as f:
        for chunk in iter(lambda : f.read(4096),b""):
            hash_md5.update(chunk)
    return str(hash_md5.hexdigest())

def playChloeHappy(use_audio_wakeup_buffer : bool = False, audio_wakeup_buffer : int = 10) -> None:

    random_audio = choice(("chloe_meow_001.wav","chloe_meow_002.wav","chloe_meow_003.wav","chloe_meow_004.wav",'chloe_trill_001.wav','chloe_trill_002.wav','chloe_trill_003.wav'))

    if use_audio_wakeup_buffer:
        for _ in range(audio_wakeup_buffer):
            PlaySound(f'{_chloe_voice_path}/dummy_audio.wav',SND_FILENAME)
    PlaySound(f'{_chloe_voice_path}/{random_audio}',SND_FILENAME)

    return None

setlocale(LC_ALL,'')


class ChloeAI:

    def __init__(self, database_location : str | None = None, database_name : str = 'datumbazo', maximum_pixels : int = 10_000_000_000, histogram_ratio_precision : int = 6, allow_truncating_images : bool = False, pdf_max_array_out_stream_len : int = 100_000_000, pdf_max_declared_stream_len : int = 100_000_000, pdf_jbig2_max_out_len : int = 75_000_000, pdf_lzw_max_out_len : int = 75_000_000, pdf_zlib_max_out_len : int = 75_000_000, pdf_zlib_recovery_in_len : int = 5_000_000, pdf_flate_max_columns : int = 250_000, pdf_flate_max_row_len : int = 4_000_000, pdf_run_len_max_out_len : int = 75_000_000, crintum_obfuscation : bool = False, chloe_vocalization : bool = False, use_audio_wakeup_buffer : bool = False, audio_wakeup_buffer : int = 10, allow_autoclear_terms : bool = False, auto_update_database : bool = False, keep_db_if_no_connection : bool = True, clear_search_update : bool = False, updateCFB_progress_display : bool = False, log_cfb_changes : bool = False, num_previous_logs : int = 32, gen_backup_iterations : bool = False, corrupted_zip_check : bool = True):

        self.valid_check_types = {'txt','log','bin','pdf','doc','img','gdb','shp','alia'}
        # Text files (.txt) and Binary files (.bin) can have data properly
        # extracted without needing to install third-party modules.
        self.valid_extensions = ['txt','bin','log']
        self.known_image_types = {'art','avif','blp','bmp','bti','c4','cals','cit','cpt','clip','cpl','dds','dib','djvu','egt','exif','gif','flif','grf','icns','heif','heic','ico','iff','ilbm','lbm','jng','jbig','jpeg','jpg','jfif','jp2','jai','jaic','jar','jd','jfm','jls','jnft','jpp','jrf','jps','jsy','jxl','jxr','jxs','jxt','kra','lbm','max','miff','mng','msp','nef','nitf','otb','pbm','pc1','pc2','pc3','pcf','pcx','pdd','pdn','pgf','pgm','pi1','pi2','pi3','pict','pct','png','pnj','pnm','pns','ppm','psb','psd','psp','px','pxm','pxr','pxz','qfx','qoi','rle','sct','sgi','rgb','int','bw','tga','targa','icb','vda','vst','pix','tiff','tif','vtf','webp','xbm','xcf','xpm','zif','cr2','dng','raw'}

        self.acceptable_chars = set(printable[:-5])
        self.null_vals = {None,'',0}

        self.crintum_obfuscation = crintum_obfuscation
        self.database_name = database_name[:]

        self.user_path = str(Path.home()).replace('\\','/')

        if database_location is None or not exists(database_location):
            self.db_path = f'{self.user_path}/Documents/{database_name}'
            if not exists(self.db_path):
                try:
                    mkdir(self.db_path)
                except Exception:
                    database_name = 'datumbazo'
                    self.db_path = f'{self.user_path}/Documents/{database_name}'
                    mkdir(self.db_path)
        else:
            database_location = database_location.replace("\\","/")
            self.db_path = f'{database_location}/{database_name}'
            try:
                for registered_user in tuple(listdir('C:/Users')):
                    if self.db_path.startswith(f"C:/Users/{registered_user}/AppData"):
                        self.db_path = f"{self.user_path}/Documents/{database_name}"
                        break
            except Exception:
                pass
            if self.db_path.startswith("C:/Windows") or self.db_path in forbidden_dirs():
                self.db_path = f'{self.user_path}/Documents/{database_name}'

        if exists(self.db_path):
            if not 'crintum_pointer.txt' in (items := set(listdir(self.db_path))) and not '_backup_crintum_pointer.txt' in items and not len(items):
                ignore_empty_line = True
                with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                    pass
            elif not 'crintum_pointer.txt' in items and len(items):
                ignore_empty_line = True
                original_name = database_name[:]
                while database_name in listdir(database_location):
                    database_name = f"{original_name}_{randstr()}"
                del original_name
                self.db_path = f'{database_location}/{database_name}'
                mkdir(f'{database_location}/{database_name}')
                with open(f'{database_location}/{database_name}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                    pass
            else:
                ignore_empty_line = False
                items = list(items)
                if '_terms_searched' in items:
                    items.remove('_terms_searched')
                if '_names_checked' in items:
                    items.remove('_names_checked')
                if 'crintum_pointer.txt' in items:
                    items.remove('crintum_pointer.txt')
                if '_backup_crintum_pointer.txt' in items:
                    items.remove('_backup_crintum_pointer.txt')
                if 'Windows_MetaInfo.zip' in items:
                    items.remove('Windows_MetaInfo.zip')
                for item in (items:= tuple(items)):
                    if isdir((item_path := f'{self.db_path}/{item}')):
                        try:
                            rmtree(item_path)
                        except Exception:
                            try:
                                remove(item_path)
                            except Exception:
                                pass
            if '_backup_crintum_pointer.txt' in (items := set(items)):
                if 'crintum_pointer.txt' in items:
                    remove('crintum_pointer.txt')
                    rename(f'{self.db_path}/_backup_crintum_pointer.txt',f'{self.db_path}/crintum_pointer.txt')
                else:
                    rename(f'{self.db_path}/_backup_crintum_pointer.txt',f'{self.db_path}/crintum_pointer.txt')
            del items
        else:
            ignore_empty_line = True
            try:
                mkdir(self.db_path)
            except Exception:
                mkdir(f'{self.user_path}/Documents/datumbazo')
            with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                pass

        self.crintum_pointer = {} ; self.path_pointer = {} ; empty_line_found = False

        if crintum_obfuscation:
            with open(f'{self.db_path}/crintum_pointer.txt',encoding='utf-8') as tf:
                while True:
                    if not (obfuscated_line := tf.readline()):
                        break
                    if '|' in (line := pax_decrypt(obfuscated_line.rstrip('\n'))):
                        self.crintum_pointer[line[:line.find('|')]] = line[line.find('|')+1:]
                        self.path_pointer[line[line.find('|')+1:]] = line[:line.find('|')]
                    else:
                        empty_line_found = True
            existing_zips = {item for item in tuple(listdir(self.db_path)) if item.endswith('.zip')}
            previous_count = len(self.crintum_pointer.keys())
            for db_archive in tuple(self.path_pointer.keys()):
                if not f"{db_archive}.zip" in existing_zips:
                    del self.crintum_pointer[self.path_pointer[db_archive]]
                    del self.path_pointer[db_archive]
            if previous_count != (num_dbs := len((db_names := tuple(self.path_pointer.keys())))):
                with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                    tf.write(pax_encrypt(f"{self.path_pointer[db_names[0]]}|{db_names[0]}"))
                    for n in range(1,num_dbs):
                        tf.write("\n%s" % (pax_encrypt(f"{self.path_pointer[db_names[n]]}|{db_names[n]}")))
        else:
            with open(f'{self.db_path}/crintum_pointer.txt',encoding='utf-8') as tf:
                while True:
                    if not (line := tf.readline()):
                        break
                    if '|' in (line := line.rstrip('\n')):
                        self.crintum_pointer[line[:line.find('|')]] = line[line.find('|')+1:].rstrip('\n')
                        self.path_pointer[line[line.find('|')+1:].rstrip('\n')] = line[:line.find('|')]
                    else:
                        empty_line_found = True
            existing_zips = {item for item in tuple(listdir(self.db_path)) if item.endswith('.zip')}
            previous_count = len(self.crintum_pointer.keys())
            for db_archive in tuple(self.path_pointer.keys()):
                if not f"{db_archive}.zip" in existing_zips:
                    del self.crintum_pointer[self.path_pointer[db_archive]]
                    del self.path_pointer[db_archive]
            if previous_count != (num_dbs := len((db_names := tuple(self.path_pointer.keys())))):
                with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                    tf.write(f"{self.path_pointer[db_names[0]]}|{db_names[0]}")
                    for n in range(1,num_dbs):
                        tf.write(f"\n{self.path_pointer[db_names[n]]}|{db_names[n]}")

        self.paths_in_db = set(self.crintum_pointer.keys())
        self.used_names = set(self.path_pointer.keys())

        if empty_line_found and not ignore_empty_line:
            backupGen(f'{self.db_path}/crintum_pointer.txt',(backup_crintum := f'{self.db_path}/_backup_crintum_pointer.txt'))
            with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                temp_pathways = tuple(self.paths_in_db)
                tf.write(f'{temp_pathways[0]}|{self.crintum_pointer[temp_pathways[0]]}')
                for n in range(1,len(temp_pathways)):
                    tf.write(f'\n{temp_pathways[n]}|{self.crintum_pointer[temp_pathways[n]]}')
            try: del temp_pathways
            except NameError: pass
            remove(backup_crintum)
            del backup_crintum

        if pypdf_imported:
            self.valid_extensions.append('pdf')
            pypdf_config.maximum_declared_stream_length = pdf_max_declared_stream_len
            # Set pdf_max_array_out_stream_len a higher value if an error is
            # produced due to it.
            pypdf_config.array_based_stream_maximum_output_length = pdf_max_array_out_stream_len
            pypdf_config.jbig2_maximum_output_length = pdf_jbig2_max_out_len
            pypdf_config.lzw_maximum_output_length = pdf_lzw_max_out_len
            pypdf_config.run_length_maximum_output_length = pdf_run_len_max_out_len
            pypdf_config.zlib_maximum_output_length = pdf_zlib_max_out_len
            pypdf_config.zlib_maximum_recovery_input_length = pdf_zlib_recovery_in_len
            pypdf_config.flate_maximum_columns = pdf_flate_max_columns
            pypdf_config.flate_maximum_row_length = pdf_flate_max_row_len

        if pil_imported:
            # More file types will be added after thorough testing.
            self.accepted_image_extensions = {'.jpg','.JPG','.jpeg','.JPEG','.png','.PNG','.tif','.TIF','.tiff','.TIFF','.webp','.WEBP','.bmp','.BMP','.dib','.DIB','.icns','.ICNS','.ico','.ICO','.jp2','.JP2','.j2k','.J2K','.jpx','.JPX','.pcx','.PCX','.tga','.TGA','.xbm','.XBM','.gif','.GIF','.apng','.APNG'}
            self.image_types = ('jpg','jpeg','png','tif','tiff','webp','bmp','dib','icns','ico','jp2','j2k','jpx','pcx','tga','xbm','gif','apng')
            self.valid_extensions = self.valid_extensions + list(self.image_types)
            # Maximum number of pixels that an image can have until the PIL module
            # throws an error.
            Image.MAX_IMAGE_PIXELS = maximum_pixels
            ImageFile.LOAD_TRUNCATED_IMAGES = allow_truncating_images

        if arcpy_imported:
            self.valid_extensions.append('gdb')
            self.valid_extensions.append('shp')
            arcpy.SetLogHistory(False)
            arcpy.SetLogMetadata(False)
            arcpy.env.autoCommit = 0
            # Setting processorType to CPU instead of GPU as the ArcPy module as
            # of writing only utilizes Nvidia GPUs exclusively.
            arcpy.env.processorType = "CPU"
            arcpy.env.parallelProcessingFactor = "75%"
            arcpy.env.overwriteOutput = False

        if docx_imported and docx2_imported:
            self.valid_extensions.append('docx')

        self.valid_extensions = set(self.valid_extensions)

        self.histogram_ratio_precision = histogram_ratio_precision
        # The following is required to heavily simplify and reduce storage space
        # requirements for saving histogram ratio data.
        self.subbing = {".a":'È','.b':'É','.c':'Ê','.d':'Ë','.f':'Ì','.g':'Í','.h':'Î','.i':'Ï','.j':'Ð','.k':'Ñ'}
        self.sub_keys = tuple(self.subbing.keys())
        self.shorthand = ['000', '00', '111111', '11111', '1111', '111', '11', '222222', '22222', '2222', '222', '22', '333333', '33333', '3333', '333', '33', '444444', '44444', '4444', '444', '44', '555555', '55555', '5555', '555', '55', '666666', '66666', '6666', '666', '66', '777777', '77777', '7777', '777', '77', '888888', '88888', '8888', '888', '88', '999999', '99999', '9999', '999', '99', 'e-', '1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.', '9.', '.0', '.1', '.2', '.3', '.4', '.5', '.6', '.7', '.8', '.9']
        self.short_ref = {'000': 'a', '00': 'b', '111111': 'c', '11111': 'd', '1111': 'f', '111': 'g', '11': 'h', '222222': 'i', '22222': 'j', '2222': 'k', '222': 'l', '22': 'm', '333333': 'n', '33333': 'o', '3333': 'p', '333': 'q', '33': 'r', '444444': 's', '44444': 't', '4444': 'u', '444': 'v', '44': 'w', '555555': 'x', '55555': 'y', '5555': 'z', '555': 'A', '55': 'B', '666666': 'C', '66666': 'D', '6666': 'E', '666': 'F', '66': 'G', '777777': 'H', '77777': 'I', '7777': 'J', '777': 'K', '77': 'L', '888888': 'M', '88888': 'N', '8888': 'O', '888': 'P', '88': 'Q', '999999': 'R', '99999': 'S', '9999': 'T', '999': 'U', '99': 'V', 'e-': 'W', '1.': 'X', '2.': 'Y', '3.': 'Z', '4.': '!', '5.': '@', '6.': '$', '7.': '?', '8.': '~', '9.': '&', '.0': '+', '.1': '=', '.2': '<', '.3': '>', '.4': '#', '.5': '`', '.6': '(', '.7': ')', '.8': '[', '.9': ']'}
        self.alphanum = tuple(f'{ascii_letters}{digits}')

        if corrupted_zip_check:
            for db_name in tuple(self.used_names):
                with ZipFile(f'{self.db_path}/{db_name}.zip') as zf:
                    if zf.testzip() != None:
                        self.removeCrintumEntry(self.path_pointer[db_name])
                        item_removed = True

        if allow_autoclear_terms:
            self.clearSearchQueryMemory()

        ignored_items = {'crintum_pointer.txt','_terms_searched'}

        # Remove redundant files and folders.
        for item in tuple(listdir(self.db_path)):
            if isdir(f'{self.db_path}/{item}') and item != '_terms_searched':
                rmtree(f'{self.db_path}/{item}')
            elif not item.endswith('.zip') and not item in ignored_items:
                remove(f'{self.db_path}/{item}')

        # Remove redundant entries from crintum_pointer.txt and zip files not
        # referenced in crintum_pointer.txt
        existing_zips = listdir(self.db_path)
        for item in tuple(ignored_items):
            if item in existing_zips:
                existing_zips.remove(item)
        existing_zips = {item[:item.rfind('.')] for item in tuple(existing_zips)}
        if len((remove_entries := tuple([db_name for db_name in tuple(self.used_names) if not db_name in existing_zips]))):
            for db_name in remove_entries:
                self.removeCrintumEntry(self.path_pointer[db_name])
        del remove_entries
        if len((db_for_deletion := tuple([zip_db for zip_db in tuple(existing_zips) if not zip_db in self.used_names]))):
            for zip_db in db_for_deletion:
                remove(f"{self.db_path}/{zip_db}.zip")
        del db_for_deletion ; del existing_zips

        if auto_update_database:
            self.updateCFB(keep_db_if_no_connection,clear_search_update,updateCFB_progress_display,log_cfb_changes,num_previous_logs,gen_backup_iterations)

        self.chloe_vocalization = chloe_vocalization
        self.wakeup_buffer = (use_audio_wakeup_buffer,audio_wakeup_buffer)

        if self.chloe_vocalization:
            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])


    def updateCFB(self, keep_db_if_no_connection : bool = True, clear_search_update : bool = False, terminal_progress_display : bool = False, log_changes : bool = False, num_previous_logs : int = 32, gen_backup_iterations : bool = False) -> None:
        #CFB stands for Chloe Felina Baseline

        if terminal_progress_display and tqdm_imported:
            sys_clear()

        # Note: Local drive refers to just the C drive. Any external or network
        # drive is considered a non-local drive. If you somehow managed to
        # rename the local drive to something other C, you are in for an
        # "interesting" time.

        change_done = False

        change_logger = {"Redacted Directories" : [], "Modified Entities" : [], "Removed Entities" : [], "Appended Entities" : []}

        def getBasicInfo(item_path : str) -> tuple:

            metadata = []

            try: metadata.append(getModifiedDate(item_path)[4:])
            except Exception: metadata.append(None)
            try: metadata.append(getModifiedDate(item_path)[4:])
            except Exception: metadata.append(None)
            try: metadata.append(str(getSizeOfItem(item_path)))
            except Exception: metadata.append(None)

            return tuple(metadata)

        def removeInvalidMetadataRef(stored_item_name : str, metadata_file_path : str) -> None:

            lines = [line.rstrip('\n') for line in tuple(open(metadata_file_path,encoding='utf-8').readlines())]

            for line in tuple(lines):
                if line[:line.find('|')] == stored_item_name:
                    lines.remove(line)
                    break

            lines = tuple(lines)

            with open(metadata_file_path,'w',encoding='utf-8') as tf:
                tf.write(lines[0])
                for n in range(1,len(lines)):
                    tf.write(f'\n{lines[n]}')

            return None

        # if gen_backup_iterations:
        #     if not exists(f'{self.db_path}/_updateCFB_logger'):
        #         mkdir(f'{self.db_path}/_updateCFB_logger')


        if win32api_imported:
            nonlocal_drives = GetLogicalDriveStrings().split('\000')[:-1]
            nonlocal_drives.remove('C:\\')
            nonlocal_drives = tuple([unc_path(drive) for drive in nonlocal_drives])
            redact_dbs = []
            if tqdm_imported:
                iterator = tqdm(tuple(self.used_names),disable = not terminal_progress_display, desc = "Finding and Removing Redundant References")
            else:
                iterator = tuple(self.used_names)
            if keep_db_if_no_connection:
                for db_name in iterator:
                    reference_directory = self.path_pointer[db_name]
                    if reference_directory.startswith('C:'):
                        if not exists(reference_directory):
                            redact_dbs.append(db_name)
                    else:
                        for explicit_drive in nonlocal_drives:
                            if reference_directory.startswith(explicit_drive):
                                if exists(explicit_drive):
                                    if not exists(reference_directory):
                                        redact_dbs.append(db_name)
            else:
                for db_name in iterator:
                    if not exists(self.path_pointer[db_name]):
                        redact_dbs.append(db_name)
            if len((redact_dbs := tuple(redact_dbs))):
                change_done = True
            if log_changes and change_done:
                for redact_db in redact_dbs:
                    self.removeCrintumEntry((temp_path := self.path_pointer[redact_db]))
                    change_logger["Redacted Directories"].append(temp_path)
                    remove(f'{self.db_path}/{redact_db}.zip')
                del temp_path
                change_logger["Redacted Directories"] = tuple(change_logger["Redacted Directories"])
            else:
                for redact_db in redact_dbs:
                    self.removeCrintumEntry(self.path_pointer[redact_db])
                    remove(f'{self.db_path}/{redact_db}.zip')
            del redact_dbs
            try: del reference_directory
            except NameError: pass
            if terminal_progress_display:
                sys_clear()
            if tqdm_imported:
                iterator = tqdm(tuple(self.used_names),disable = not terminal_progress_display, desc = "Updating References")
            else:
                iterator = tuple(self.used_names)
            for db_name in iterator:
                ref_path = self.path_pointer[db_name]
                stored_items = {}
                with ZipFile(f'{self.db_path}/{db_name}.zip') as zf:
                    if '_alia_dosieroj.txt' in (items := set(zf.namelist())):
                        with zf.open('_alia_dosieroj.txt') as tf:
                            while True:
                                if not (line := tf.readline()):
                                    break
                                line = decodeZipTxtLine(line).split('|')
                                stored_items[line[0]] = ('ALIA',line[1],line[2],line[-1])
                        items.remove('_alia_dosieroj.txt')
                    if '_metadata.txt' in items:
                        with zf.open('_metadata.txt') as tf:
                            while True:
                                if not (line := tf.readline()):
                                    break
                                line = decodeZipTxtLine(line).split('|')
                                stored_items[f"{line[0][:line[0].rfind('_')]}.{line[0][line[0].rfind('_')+1:]}"] = tuple(line[1:5])
                        items.remove('_metadata.txt')
                    for item in tuple(items):
                        if item.lower().endswith('_gdb_metadata.txt'):
                            gdb_name = item[:item.rfind('_')]
                            gdb_name = f"{gdb_name[:gdb_name.rfind('_')]}.{gdb_name[gdb_name.rfind('_')+1:]}"
                            stored_items[gdb_name] = ['GDB',{}]
                            with zf.open(item) as tf:
                                while True:
                                    if not (line := tf.readline()):
                                        break
                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                    stored_items[gdb_name][1][line[0]] = line[1:]
                real_info = {}
                try:
                    for item in tuple([item for item in tuple(listdir(ref_path))]):
                        if isfile((current_real_item := f'{ref_path}/{item}')):
                            real_info[item] = (getModifiedDate(current_real_item)[4:],getCreatedDate(current_real_item)[4:],getSizeOfItem(current_real_item))
                        elif isdir(f'{ref_path}/{item}') and item.lower().endswith('.gdb'):
                            real_info[item] = {}
                            for gdb_item in tuple(listdir(current_real_item)):
                                if not gdb_item.lower().endswith('.lock'):
                                    if (item_size := getSizeOfItem(current_real_item)) is None:
                                        item_size = -1
                                    real_info[item][gdb_item] = (getModifiedDate(f'{current_real_item}/{gdb_item}')[4:],getCreatedDate(f'{current_real_item}/{gdb_item}')[4:],item_size)
                except Exception:
                    if keep_db_if_no_connection:
                        continue
                    else:
                        self.removeCrintumEntry(ref_path)
                        remove(f'{self.db_path}/{db_name}.zip')
                        continue
                testing_set = set(stored_items.keys())
                for item in tuple(real_info.keys()):
                    if not item in testing_set:
                        change_done = True
                        if log_changes:
                            change_logger["Appended Entities"].append(f'{self.path_pointer[db_name]}\\{item}')
                        del real_info[item]
                        if not exists(f'{self.db_path}/{db_name}'):
                            self.uncompressZIP(db_name)
                        if not '.' in item:
                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                        else:
                            match (extension := item[item.rfind('.')+1:]):
                                case 'txt':
                                    try:
                                        if not self.archive_txt_data(f'{ref_path}/{item}',db_name):
                                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                    except Exception:
                                        self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                case 'log':
                                    try:
                                        if not self.archive_log_data(f'{ref_path}/{item}',db_name):
                                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                    except Exception:
                                        self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                case 'bin':
                                    try:
                                        if not self.archive_bin_data(f'{ref_path}/{item}',db_name):
                                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                    except Exception:
                                        self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                case 'docx':
                                    if not pypdf_imported or not pil_imported:
                                        self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                    else:
                                        try:
                                            if not self.archive_doc_data(f'{ref_path}/{item}',db_name):
                                                self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                        except Exception:
                                            if exists(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'):
                                                rmtree(f'{self.db_path}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}')
                                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                case 'pdf':
                                    if not pypdf_imported or not pil_imported:
                                        self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                    else:
                                        try:
                                            if not self.archive_pdf_data(f'{ref_path}/{item}',db_name):
                                                self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                        except Exception:
                                            if exists(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'):
                                                rmtree(f'{self.db_path}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}')
                                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                case 'shp':
                                    if not arcpy_imported:
                                        self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                    else:
                                        try:
                                            if not self.archive_shp_data(f'{ref_path}/{item}',db_name):
                                                self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                        except Exception:
                                            if exists(f'{self.db_path}/{db_name}/_shp_files'):
                                                if not len(listdir(f'{self.db_path}/{db_name}/_shp_files')):
                                                    try:
                                                        remove(f'{self.db_path}/{db_name}/_shp_files')
                                                    except Exception:
                                                        rmtree(f'{self.db_path}/{db_name}/_shp_files')
                                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                case 'gdb':
                                    if not arcpy_imported:
                                        # placeholder
                                        pass
                                    else:
                                        try:
                                            if not self.archive_gdb_data(f'{ref_path}/{item}',db_name):
                                                if exists(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'):
                                                    rmtree(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}')
                                                if exists(f'{self.db_path}/{db_name}/TeMp_FiLeGeOdAtAbAsE_6789_10_123456790.gdb'):
                                                    rmtree(f'{self.db_path}/{db_name}/TeMp_FiLeGeOdAtAbAsE_6789_10_123456790.gdb')
                                                if exists(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}_metadata.txt'):
                                                    remove(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}_metadata.txt')
                                                if exists(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}_item_types.txt'):
                                                    remove(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}_item_types.txt')
                                        except Exception:
                                            if exists(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'):
                                                rmtree(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}')
                                            if exists(f'{self.db_path}/{db_name}/TeMp_FiLeGeOdAtAbAsE_6789_10_123456790.gdb'):
                                                rmtree(f'{self.db_path}/{db_name}/TeMp_FiLeGeOdAtAbAsE_6789_10_123456790.gdb')
                                            if exists(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}_metadata.txt'):
                                                remove(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}_metadata.txt')
                                            if exists(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}_item_types.txt'):
                                                remove(f'{self.db_path}/{db_name}/{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}_item_types.txt')
                                case _:
                                    if extension in self.image_types:
                                        if not pil_imported:
                                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                        else:
                                            try:
                                                if not self.archive_img_data(f'{ref_path}/{item}',db_name):
                                                    self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                            except Exception:
                                                if exists(f'{self.db_path}/{db_name}/_images'):
                                                    if not len(listdir(f'{self.db_path}/{db_name}/_images')):
                                                        try:
                                                            remove(f'{self.db_path}/{db_name}/_images')
                                                        except Exception:
                                                            rmtree(f'{self.db_path}/{db_name}/_images')
                                            self.archive_alia_data(f'{ref_path}/{item}',db_name)
                                    else:
                                        self.archive_alia_data(f'{ref_path}/{item}',db_name)
                testing_set = set(real_info.keys())
                redacted_metadata_items = set() ; redacted_image_items = set() ; redacted_alia_items = set() ; remove_gis_ref = set()
                for item in tuple(stored_items.keys()):
                    if not item in testing_set:
                        change_done = True
                        if log_changes:
                            change_logger["Redacted Entities"].append(f'{self.path_pointer[db_name]}\\{item}')
                        if not exists(f'{self.db_path}/{db_name}'):
                            self.uncompressZIP(db_name)
                        del stored_items[item]
                        match stored_items[item][0]:
                            case 'TXT':
                                redacted_metadata_items.add((item_name := f'{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'))
                                remove(f'{self.db_path}/{db_name}/_txt_files/{item_name}.txt')
                            case 'LOG':
                                redacted_metadata_items.add((item_name := f'{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'))
                                remove(f'{self.db_path}/{db_name}/_log_files/{item_name}.log')
                            case 'DOC' | 'PDF' | 'BIN':
                                redacted_metadata_items.add((item_name := f'{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'))
                                rmtree(f'{self.db_path}/{db_name}/{item_name}')
                            case 'SHP':
                                redacted_metadata_items.add((item_name := f'{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'))
                                remove_gis_ref.add(item_name)
                                remove(f'{self.db_path}/{db_name}/_shp_files/{item_name}.txt')
                            case 'IMG':
                                redacted_metadata_items.add((item_name := f'{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'))
                                redacted_image_items.add(item_name)
                                remove(f'{self.db_path}/{db_name}/_images/{item_name}.txt')
                            case 'GDB':
                                item_name = f'{item[:item.rfind(".")]}_{item[item.rfind(".")+1:]}'
                                rmtree(f'{self.db_path}/{db_name}/{item_name}')
                                remove(f'{self.db_path}/{db_name}/{item_name}_metadata.txt')
                                remove(f'{self.db_path}/{db_name}/{item_name}_item_types.txt')
                            case _:
                                # ALIA
                                redacted_alia_items.add(item)
                if len(redacted_metadata_items):
                    gis_ref_items = [line.replace('\n','').split('|') for line in tuple(open(f'{self.db_path}/{db_name}/_gis_object_type_ref.txt',encoding='utf-8').readlines())]
                    for item in tuple(gis_ref_items):
                        if item[0] in remove_gis_ref:
                            gis_ref_items.remove(item)
                    if len((gis_ref_items := tuple(gis_ref_items))):
                        with open(f'{self.db_path}/{db_name}/_gis_object_type_ref.txt','w',encoding='utf-8') as tf:
                            tf.write('|'.join(gis_ref_items[0]))
                            for n in range(1,len(gis_ref_items)):
                                tf.write("\n%s" % ('|'.join(gis_ref_items[n])))
                    else:
                        remove(f'{self.db_path}/{db_name}/_gis_object_type_ref.txt')
                    if len(redacted_image_items):
                        if len((firstlines := tuple([line.rstrip('\n') for line in tuple(open(f'{self.db_path}/{db_name}/_firstline_image_files.txt',encoding='utf-8').readlines()) if not line[:line.rfind(' ')] in redacted_image_items]))):
                            with open(f'{self.db_path}/{db_name}/_firstline_image_files.txt','w',encoding='utf-8') as tf:
                                tf.write(firstlines[0])
                                for n in range(1,len(firstlines)):
                                    tf.write(f'\n{firstlines[n]}')
                        else:
                            remove(f'{self.db_path}/{db_name}/_firstline_image_files.txt')
                            rmtree(f'{self.db_path}/{db_name}/_images')
                        del firstlines
                    if len((new_lines := tuple([line.rstrip('\n') for line in tuple(open(f'{self.db_path}/{db_name}/_metadata.txt',encoding='utf-8').readlines()) if not line[:line.find('|')] in redacted_metadata_items]))):
                        with open(f'{self.db_path}/{db_name}/_metadata.txt','w',encoding='utf-8') as tf:
                            tf.write(new_lines[0])
                            for n in range(1,len(new_lines)):
                                tf.write(f'\n{new_lines[n]}')
                    else:
                        remove(f'{self.db_path}/{db_name}/_metadata.txt')
                    if exists(f'{self.db_path}/{db_name}/_txt_files'):
                        if not len(listdir(f'{self.db_path}/{db_name}/_txt_files')):
                            rmtree(f'{self.db_path}/{db_name}/_txt_files')
                    if exists(f'{self.db_path}/{db_name}/_log_files'):
                        if not len(listdir(f'{self.db_path}/{db_name}/_log_files')):
                            rmtree(f'{self.db_path}/{db_name}/_log_files')
                    if exists(f'{self.db_path}/_{db_name}/_shp_files'):
                        if not len(listdir(f'{self.db_path}/_{db_name}/_shp_files')):
                            rmtree(f'{self.db_path}/_{db_name}/_shp_files')
                    del new_lines
                if len(redacted_alia_items):
                    if len((new_lines := tuple([line.rstrip('\n') for line in tuple(open(f'{self.db_path}/{db_name}/_alia_dosieroj.txt',encoding='utf-8').readlines()) if not line[:line.find('|')] in redacted_alia_items]))):
                        with open(f'{self.db_path}/{db_name}/_alia_dosieroj.txt','w',encoding='utf-8') as tf:
                            tf.write(new_lines[0])
                            for n in range(1,len(new_lines)):
                                tf.write(f'\n{new_lines[n]}')
                    else:
                        remove(f'{self.db_path}/{db_name}/_alia_dosieroj.txt')
                # modified_items = set() ; modified_alia_items = set()
                # for item in tuple(stored_items.keys()):
                #     if item in testing_set:
                #         if stored_items[item][1] != real_info[item][0] or stored_items[item][2] != real_info[item][1] or stored_items[item][3] != real_info[item][2]:
                #             change_done = True
                #             if log_changes:
                #                 change_logger["Modified Entities"].append(f'{self.path_pointer[db_name]}\\{item}')
                #             if not exists(f'{self.db_path}/{db_name}'):
                #                 self.uncompressZIP(db_name)
                #             match stored_items[item][0]:
                #                 case 'TXT':
                #                     remove('%s/%s/_txt_files/%s_%s.txt' % (self.db_path,db_name,item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                     modified_items.add("%s_%s" % (item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                 case 'LOG':
                #                     remove('%s/%s/_log_files/%s_%s.log' % (self.db_path,db_name,item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                     modified_items.add("%s_%s" % (item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                 case 'DOC':
                #                     rmtree('%s/%s/%s_%s' % (self.db_path,db_name,item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                     modified_items.add("%s_%s" % (item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                 case 'PDF':
                #                     rmtree('%s/%s/%s_%s' % (self.db_path,db_name,item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                     modified_items.add("%s_%s" % (item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                 case 'SHP':
                #                     remove('%s/%s/_shp_files/%s_%s.txt' % (self.db_path,db_name,item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                     modified_items.add("%s_%s" % (item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                 case 'GDB':
                #                     rmtree('%s/%s/%s_%s' % (self.db_path,db_name,item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                     remove('%s/%s/%s_%s_metadata.txt' % (self.db_path,db_name,item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                     modified_items.add("%s_%s" % (item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                 case 'IMG':
                #                     remove('%s/%s/_images/%s_%s.txt' % (self.db_path,db_name,item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                     modified_items.add("%s_%s" % (item[:item.rfind('.')],item[item.rfind('.')+1:]))
                #                 case _:
                #                     modified_alia_items.add(item)
                # if len(modified_items):
                #     pass
                # if len(modified_alia_items):
                #     pass
                if exists(f'{self.db_path}/{db_name}'):
                    if not len(listdir(f'{self.db_path}/{db_name}')):
                        try:
                            remove(f'{self.db_path}/{db_name}')
                        except Exception:
                            rmtree(f'{self.db_path}/{db_name}')
                        self.removeCrintumEntry(ref_path)
                        remove(f'{self.db_path}/{db_name}.zip')
                    else:
                        remove(f'{self.db_path}/{db_name}.zip')
                        self.compressToZIP(db_name)

        # if log_changes:
        #     completion_time_str = str(datetime.now())

        if change_done and clear_search_update:
            self.clearSearchQueryMemory()

        # if change_done and log_changes:
        #
        #     if '.' in (completion_time_str := completion_time_str.replace(":","_")):
        #         # fractional/decimal seconds are not needed
        #         completion_time_str = completion_time_str[:completion_time_str.rfind('.')]
        #     change_findings = []
        #     for change_type in tuple(change_logger.keys()):
        #         if len(change_logger[change_type]):
        #             for item in change_logger[change_type]:
        #                 change_findings.append(f"{item}|{change_type}")
        #     del change_logger
        #     change_findings = tuple(change_findings)
        #     if not exists(f'{self.db_path}/_updateCFB_logger'):
        #         mkdir(f'{self.db_path}/_updateCFB_logger')
        #         with open(f'{self.db_path}/_updateCFB_logger/{completion_time_str}.txt','w',encoding='utf-8') as tf:
        #             tf.write(change_findings[0])
        #             for n in range(1,len(change_findings)):
        #                 tf.write(f'\n{change_findings[n]}')
        #     else:
        #         pass

        if terminal_progress_display:
            sys_clear()

        return None


    def appendCrintumEntry(self, reference_directory : str, corresponding_folder : str) -> None:

        if self.crintum_obfuscation:
            if not len(self.used_names):
                with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                    tf.write(pax_encrypt(f"{reference_directory}|{corresponding_folder}"))
            else:
                with open(f'{self.db_path}/crintum_pointer.txt','a',encoding='utf-8') as tf:
                    tf.write("\n%s" % (pax_encrypt(f'{reference_directory}|{corresponding_folder}')))
        else:
            if not len(self.used_names):
                with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                    tf.write(f"{reference_directory}|{corresponding_folder}")
            else:
                with open(f'{self.db_path}/crintum_pointer.txt','a',encoding='utf-8') as tf:
                    tf.write(f"\n{reference_directory}|{corresponding_folder}")

        self.used_names.add(corresponding_folder)
        self.paths_in_db.add(reference_directory)
        self.crintum_pointer[reference_directory] = corresponding_folder
        self.path_pointer[corresponding_folder] = reference_directory

        return None


    def removeCrintumEntry(self, reference_directory : str) -> None:

        del self.crintum_pointer[reference_directory]

        # Failsafe
        backupGen(f'{self.db_path}/crintum_pointer.txt',(backup_crintum := f'{self.db_path}/_backup_crintum_pointer.txt'))

        self.path_pointer.clear()

        self.paths_in_db = set(self.crintum_pointer.keys())
        self.used_names = set([self.crintum_pointer[pathway] for pathway in tuple(self.paths_in_db)])
        self.path_pointer = {self.crintum_pointer[pathway] : pathway for pathway in tuple(self.paths_in_db)}

        temp_pathways = tuple(self.paths_in_db)

        if self.crintum_obfuscation:
            with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                tf.write(pax_encrypt(f"{temp_pathways[0]}|{self.crintum_pointer[temp_pathways[0]]}"))
                for n in range(1,len(temp_pathways)):
                    tf.write("\n%s" % (pax_encrypt(f'{temp_pathways[n]}|{self.crintum_pointer[temp_pathways[n]]}')))
        else:
            with open(f'{self.db_path}/crintum_pointer.txt','w',encoding='utf-8') as tf:
                tf.write(f"{temp_pathways[0]}|{self.crintum_pointer[temp_pathways[0]]}")
                for n in range(1,len(temp_pathways)):
                    tf.write(f"\n{temp_pathways[n]}|{self.crintum_pointer[temp_pathways[n]]}")

        remove(backup_crintum)

        return None


    def compressToZIP(self, archive_db_name : str) -> bool:

        current_dir = getcwd().replace('\\','/')

        chdir(f'{self.db_path}/{archive_db_name}')

        match len((items := tuple(listdir()))):
            case 0:
                chdir(current_dir)
                return False
            case 1:
                if items[0] != '_alia_dosieroj.txt':
                    chdir(current_dir)
                    return False
            case _:
                pass

        for item in tuple(listdir()):
            if isdir((test_path := f'{getcwd()}/{item}')):
                if not len(listdir(item)):
                    try:
                        remove(test_path)
                    except Exception:
                        rmtree(test_path)

        if len((items := tuple(listdir()))) <= 1 and not '_alia_dosieroj.txt' in items:
            chdir(current_dir)
            return False

        # Best balance of compression and ability to quickly read data from
        # archival file.
        with ZipFile(f'{archive_db_name}.zip','w',ZIP_DEFLATED,True,9) as zf:
            for item in items:
                if isfile(item):
                    zf.write(item)
                else:
                    zf.write(item)
                    for sub_item in tuple(listdir(item)):
                        zf.write(f'{item}/{sub_item}')

        createCopy(f'{self.db_path}/{archive_db_name}/{archive_db_name}.zip',f'{self.db_path}/{archive_db_name}.zip')

        chdir(current_dir)

        rmtree(f'{self.db_path}/{archive_db_name}')

        return True


    def uncompressZIP(self, archive_db_name : str) -> None:

        original_dir = getcwd().replace('\\','/')

        mkdir(f'{self.db_path}/{archive_db_name}')

        zf = ZipFile(f'{self.db_path}/{archive_db_name}.zip')
        chdir(f'{self.db_path}/{archive_db_name}')
        zf.extractall()
        zf.close()

        chdir(original_dir)

        return None


    def getNestedDirectoryData(self, top_directory_path : str, clear_terms_searched : bool = True, excluded_explicit_path : str | set | list | tuple | None = None, terminal_progress_display : bool = False) -> None:

        if not exists(top_directory_path):
            return None

        if excluded_explicit_path is None:
            for root,dirs,files in walker(top_directory_path):
                if not "$RECYCLE.BIN" in (root := root.replace('\\','/')) and not self.db_path in root:
                    self.getDirectoryData(root,clear_terms_searched,terminal_progress_display)
        elif isinstance(excluded_explicit_path,str):
            excluded_explicit_path = excluded_explicit_path.replace('\\','/')
            for root,dirs,files in walker(top_directory_path):
                if not "$RECYCLE.BIN" in (root := root.replace('\\','/')) and not self.db_path in root and root != excluded_explicit_path:
                    self.getDirectoryData(root,clear_terms_searched,terminal_progress_display)
        else:
            excluded_explicit_path = {item.replace('\\','/') for item in tuple(excluded_explicit_path)}
            for root,dirs,files in walker(top_directory_path):
                if not "$RECYCLE.BIN" in (root := root.replace('\\','/')) and not self.db_path in root and not root in excluded_explicit_path:
                    self.getDirectoryData(root,clear_terms_searched,terminal_progress_display)

        if self.chloe_vocalization:
            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])

        return None


    def getDirectoryData(self, reference_directory : str, clear_terms_searched : bool = True, terminal_progress_display : bool = False) -> None:

        if terminal_progress_display and tqdm_imported:
            sys_clear()

        reference_directory = reference_directory.replace('\\','/').rstrip("/")

        # This is to account for mapped network drives.
        if not exists((reference_directory := unc_path(reference_directory))):
            # Account for weird abnormality.
            return None

        if reference_directory in self.paths_in_db or reference_directory.lower().endswith('.gdb') or reference_directory == self.db_path:
            return None
        else:
            items = {}
            for name in tuple(listdir(reference_directory)):
                if isfile(f'{reference_directory}/{name}'):
                    if (temp_name := name.lower()).endswith('.shp'):
                        items[name] = 'SHP'
                    elif temp_name.endswith('.txt'):
                        items[name] = 'TXT'
                    elif temp_name.endswith('.log'):
                        items[name] = 'LOG'
                    elif temp_name.endswith('.pdf'):
                        items[name] = 'PDF'
                    elif temp_name.endswith('.docx'):
                        items[name] = 'DOC'
                    elif temp_name.endswith('.bin'):
                        items[name] = 'BIN'
                    elif name[name.rfind("."):] in self.accepted_image_extensions and '.' in name:
                        items[name] = 'IMG'
                    else:
                        items[name] = 'ALIA'
                elif name.lower().endswith('.gdb'):
                    items[name] = 'GDB'
            if len(items):
                archive_db_name = randstr(12)
                while archive_db_name in self.used_names:
                    archive_db_name = randstr(12)
                mkdir(f'{self.db_path}/{archive_db_name}')
                if tqdm_imported:
                    names = tqdm(tuple(items.keys()), disable = not terminal_progress_display, desc = reference_directory[reference_directory.rfind('/')+1:])
                else:
                    names = tuple(items.keys())
                for name in names:
                    match items[name]:
                        case 'GDB':
                            if arcpy_imported:
                                try:
                                    if not self.archive_gdb_data(f'{reference_directory}/{name}',archive_db_name):
                                        if exists(f'{self.db_path}/{archive_db_name}/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}'):
                                            rmtree(f'{self.db_path}/{archive_db_name}/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}')
                                except Exception:
                                    if exists(f'{self.db_path}/{archive_db_name}/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}'):
                                        rmtree(f'{self.db_path}/{archive_db_name}/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}')
                        case 'SHP':
                            if arcpy_imported:
                                try:
                                    if not self.archive_shp_data(f'{reference_directory}/{name}',archive_db_name):
                                        self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                                except Exception:
                                    if exists(f'{self.db_path}/{archive_db_name}/_shp_files/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}.txt'):
                                        remove(f'{self.db_path}/{archive_db_name}/_shp_files/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}.txt')
                                        if not len(listdir(f'{self.db_path}/{archive_db_name}/_shp_files')):
                                            rmtree(f'{self.db_path}/{archive_db_name}/_shp_files')
                                    self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                            else:
                                self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                        case 'TXT':
                            try:
                                if not self.archive_txt_data(f'{reference_directory}/{name}',archive_db_name):
                                    self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                            except Exception:
                                if exists(f'{self.db_path}/{archive_db_name}/_txt_files/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}.txt'):
                                    remove(f'{self.db_path}/{archive_db_name}/_txt_files/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}.txt')
                                    if not len(f'{self.db_path}/{archive_db_name}/_txt_files'):
                                        rmtree(f'{self.db_path}/{archive_db_name}/_txt_files')
                                self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                        case 'LOG':
                            try:
                                if not self.archive_log_data(f'{reference_directory}/{name}',archive_db_name):
                                    self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                            except Exception:
                                if exists(f'{self.db_path}/{archive_db_name}/_log_files/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}.log'):
                                    remove(f'{self.db_path}/{archive_db_name}/_log_files/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}.log')
                                    if not len(f'{self.db_path}/{archive_db_name}/_log_files'):
                                        rmtree(f'{self.db_path}/{archive_db_name}/_log_files')
                                self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                        case 'BIN':
                            try:
                                if not self.archive_bin_data(f'{reference_directory}/{name}',archive_db_name):
                                    self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                            except Exception:
                                self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                        case 'PDF':
                            if pypdf_imported and pil_imported:
                                try:
                                    if not self.archive_pdf_data(f'{reference_directory}/{name}',archive_db_name):
                                        self.archive_alia_data(f'{reference_directory}/{name}')
                                except Exception:
                                    # accounts for something going wrong when attempting to access information from PDFs
                                    if exists(f'{self.db_path}/{archive_db_name}/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}'):
                                        rmtree(f'{self.db_path}/{archive_db_name}/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}')
                                    self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                            else:
                                self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                        case 'DOC':
                            if 'docx' in self.valid_extensions and pil_imported:
                                try:
                                    self.archive_doc_data(f'{reference_directory}/{name}',archive_db_name)
                                except Exception:
                                    # accounts for something going wrong when attempting to access information from Word documents
                                    if exists(f'{self.db_path}/{archive_db_name}/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}'):
                                        rmtree(f'{self.db_path}/{archive_db_name}/{name[:name.rfind(".")]}_{name[name.rfind(".")+1:]}')
                                    self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                            else:
                                self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                        case 'IMG':
                            if pil_imported:
                                if not self.archive_img_data(f'{reference_directory}/{name}',archive_db_name):
                                    self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                            else:
                                self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                        case _:
                            self.archive_alia_data(f'{reference_directory}/{name}',archive_db_name)
                if exists(f'{self.db_path}/{archive_db_name}/TeMp_FiLeGeOdAtAbAsE_6789_10.gdb'):
                    try:
                        arcpy.management.Delete(f'{self.db_path}/{archive_db_name}/TeMp_FiLeGeOdAtAbAsE_6789_10.gdb')
                    except Exception:
                        rmtree(f'{self.db_path}/{archive_db_name}/TeMp_FiLeGeOdAtAbAsE_6789_10.gdb')
                if self.compressToZIP(archive_db_name):
                    self.appendCrintumEntry(reference_directory,archive_db_name)
                    if clear_terms_searched:
                        self.clearSearchQueryMemory()
                if exists(f'{self.db_path}/{archive_db_name}'):
                    rmtree(f'{self.db_path}/{archive_db_name}')

        return None


    def getImageInformation(self, image_path : str) -> tuple[str] | None:

        # This seemingly overly complex algorithm for extracting histogram ratios
        # is necessary to condense the information into the fewest number of lines
        # possible while still making ratios "unique" to images, minimize storage
        # space, minimize active RAM usage, and to be as fast as possible.

        try:
            zero_counter = 0 ; histo_ratio = [] ; first_line = True
            with localcontext() as ctx:
                ctx.prec = self.histogram_ratio_precision
                with Image.open(image_path) as image_file:
                    total = Decimal(sum((histo_data := array('Q',image_file.histogram()))))
                deci_100 = Decimal(100)
                for num in histo_data:
                    if (val := float(Decimal(num) / total * deci_100)) == 0:
                        zero_counter += 1
                    else:
                        if (current_val := str(round(val,6))) in ('0.0','1'):
                            if (pnt_index := current_val.find('.')) != -1:
                                current_val = f'{current_val[:pnt_index+1]}{current_val[pnt_index+1:pnt_index+3]}{current_val[current_val.find("e-")]}'
                        if current_val.startswith("0."):
                            current_val = current_val[1:]
                        if "e-0" in current_val:
                            current_val = current_val.replace("e-0","e-")
                        if zero_counter == 0:
                            if first_line:
                                histo_ratio.append(current_val)
                                first_line = False
                            else:
                                histo_ratio.append(current_val)
                        else:
                            if first_line:
                                histo_ratio.append(f"0:{zero_counter-1}")
                                histo_ratio.append(current_val)
                                first_line = False
                            else:
                                histo_ratio[-1] = f"{histo_ratio[-1]}:{zero_counter}"
                                histo_ratio.append(current_val)
                            zero_counter = 0

            if zero_counter > 0:
                if histo_ratio[-1].find(":") != -1:
                    histo_ratio[-1] = f'{histo_ratio[-1]}:{int(histo_ratio[-1][histo_ratio[-1].find(":")+1:])+zero_counter}'
                else:
                    histo_ratio[-1] = f"{histo_ratio[-1]}:{zero_counter}"

            del deci_100 ; del zero_counter ; del histo_data ; del total ; del first_line

            try: del current_val
            except NameError: pass
            try: del val
            except NameError: pass
            try: del pnt_index
            except NameError: pass

        except Image.DecompressionBombError:
            return None
        except Exception:
            return None

        loop_variable = True ; start_index = 0

        while loop_variable:
            passed = True ; num_matches = 0
            try:
                for n in range(start_index,len(histo_ratio)-1):
                    if histo_ratio[n].find(":") != -1 and histo_ratio[n+1].find(":") != -1:
                        if histo_ratio[n] == histo_ratio[n+1]:
                            num_matches = 2
                            for x in range(n+2,len(histo_ratio)-1):
                                if histo_ratio[n] == histo_ratio[x]:
                                    num_matches += 1
                                else:
                                    histo_ratio[n] = f"{histo_ratio[n]}^{num_matches}"
                                    for z in range(num_matches-1):
                                        histo_ratio.pop(n+1)
                                    num_matches = 0 ; passed = False ; start_index = n+1
                                    break
                    elif histo_ratio[n].find(':') != -1:
                        continue
                    elif histo_ratio[n+1].find(":") == -1:
                        if histo_ratio[n] == histo_ratio[n+1]:
                            num_matches = 2
                            for x in range(n+2,len(histo_ratio)-1):
                                if histo_ratio[x].find(':') == -1:
                                    if histo_ratio[n] == histo_ratio[x]:
                                        num_matches += 1
                                    else:
                                        histo_ratio[n] = f"{histo_ratio[n]}*{num_matches}"
                                        for z in range(num_matches-1):
                                            histo_ratio.pop(n+1)
                                        num_matches = 0 ; passed = False ; start_index = n+1
                                        break
                                else:
                                    if histo_ratio[n] == histo_ratio[x][:histo_ratio[x].find(":")]:
                                        histo_ratio[n] = f"{histo_ratio[n]}*{num_matches+1}{histo_ratio[x][histo_ratio[x].find(':'):]}"
                                        for z in range(num_matches-1):
                                            histo_ratio.pop(n+1)
                                        num_matches = 0 ; passed = False ; start_index = n+1
                                        break
                                    else:
                                        histo_ratio[n] = f"{histo_ratio[n]}*{num_matches}"
                                        for z in range(num_matches-1):
                                            histo_ratio.pop(n+1)
                                        num_matches = 0 ; passed = False ; start_index = n+1
                                        break
                            if not passed:
                                break
                if passed:
                    break
            except IndexError:
                break

        del loop_variable ; del passed ; del start_index

        for n in range(len(histo_ratio)):
            for item in self.shorthand:
                if item in histo_ratio[n]:
                    histo_ratio[n] = histo_ratio[n].replace(item,self.short_ref[item])

        for n in range(len(histo_ratio)):
            if histo_ratio[n].startswith("."):
                for x in self.sub_keys:
                    if histo_ratio[n].startswith(x):
                        histo_ratio[n] = f'{self.subbing[x]}{histo_ratio[n][2:]}'

        adjacent_match = [[histo_ratio[0]]]
        current_index = 0

        for n in range(len(histo_ratio)-1):
            if histo_ratio[n][0] == histo_ratio[n+1][0] and not ':' in histo_ratio[n] and not '^' in histo_ratio[n] and not '*' in histo_ratio[n]:
                adjacent_match[current_index].append(histo_ratio[n+1])
            else:
                adjacent_match[-1] = tuple(adjacent_match[-1])
                adjacent_match.append([histo_ratio[n+1]])
                current_index += 1

        adjacent_match[-1] = tuple(adjacent_match[-1])
        adjacent_match = tuple(adjacent_match)

        histo_ratio = []

        for match in adjacent_match:
            if len(match) != 1:
                new_str = f"{match[0][0]}|"
                for item in match:
                    new_str = f"{new_str}{item[1:]}"
                histo_ratio.append(new_str)
            else:
                histo_ratio.append(match[0])

        return tuple(histo_ratio)


    def archive_txt_data(self, txt_path : str, archive_db_name : str) -> bool:

        if (baseline_metadata := getBaselineMetadata(txt_path)) is None:
            return False

        baseline_metadata = '|'.join(baseline_metadata)

        if not exists((txt_folder := f"{self.db_path}/{archive_db_name}/_txt_files")):
            mkdir(txt_folder)

        new_txt_file = f"{txt_folder}/{txt_path[txt_path.rfind('/')+1:]}"

        try:
            createCopy(txt_path,new_txt_file)

            # This is to disable txt files flagged as read-only. This does NOT
            # modify the permissions of the original txt file.
            chmod(new_txt_file,S_IRWXU)

            rename(new_txt_file,(renamed_txt_file := f'{new_txt_file[:new_txt_file.rfind("/")]}/{new_txt_file[new_txt_file.rfind("/")+1:new_txt_file.rfind(".")]}_{new_txt_file[new_txt_file.rfind(".")+1:]}.txt'))

            new_txt_file = renamed_txt_file[:]
            del renamed_txt_file

            if (txt_lines := getTxtFileLines(new_txt_file)) is None:
                if exists(txt_folder):
                    if not len(listdir(txt_folder)):
                        rmtree(txt_folder)
                return False

            counter = 0

            with open(new_txt_file,'w',encoding='utf-8') as tf:
                tf.write(txt_lines[0])
                counter += 1
                for n in range(1,len(txt_lines)):
                    tf.write(f"\n{txt_lines[n]}")
                    counter += 1

            del txt_lines

            if not exists((_metadata := f'{self.db_path}/{archive_db_name}/_metadata.txt')):
                try:
                    with open(_metadata,'w',encoding='utf-8') as tf:
                        tf.write(f"{new_txt_file[new_txt_file.rfind('/')+1:][:-4]}|TXT|{baseline_metadata}|{counter}")
                except UnicodeEncodeError:
                    with open(_metadata,'w',encoding='latin-1') as tf:
                        tf.write(f"{new_txt_file[new_txt_file.rfind('/')+1:][:-4]}|TXT|{baseline_metadata}|{counter}")
            else:
                try:
                    with open(_metadata,'a',encoding='utf-8') as tf:
                        tf.write(f"\n{new_txt_path[new_txt_path.rfind('/')+1:][:-4]}|TXT|{baseline_metadata}|{counter}")
                except UnicodeEncodeError:
                    with open(_metadata,'a',encoding='latin-1') as tf:
                        tf.write(f"\n{new_txt_path[new_txt_path.rfind('/')+1:][:-4]}|TXT|{baseline_metadata}|{counter}")
        except Exception:
            if exists(txt_folder):
                if not len(listdir(txt_folder)):
                    rmtree(txt_folder)
                else:
                    if exists(new_txt_file):
                        remove(new_txt_file)

        return True


    def archive_log_data(self, log_path : str, archive_db_name : str) -> bool:

        if (baseline_metadata := getBaselineMetadata(log_path)) is None:
            return False

        baseline_metadata = '|'.join(baseline_metadata)

        if not exists((log_folder := f"{self.db_path}/{archive_db_name}/_log_files")):
            mkdir(log_folder)

        new_log_file = f"{log_folder}/{log_path[log_path.rfind('/')+1:]}"

        try:
            createCopy(log_path,new_log_file)

            # This is to disable log files flagged as read-only. This does NOT
            # modify the permissions of the original log file.
            chmod(new_log_file,S_IRWXU)

            rename(new_log_file,(renamed_log_file := f'{new_log_file[:new_log_file.rfind("/")]}/{new_log_file[new_log_file.rfind("/")+1:new_log_file.rfind(".")]}_{new_log_file[new_log_file.rfind(".")+1:]}.log'))

            new_log_file = renamed_log_file[:]
            del renamed_log_file

            if (log_lines := getTxtFileLines(new_log_file)) is None:
                if exists(log_folder):
                    if not len(listdir(log_folder)):
                        rmtree(log_folder)
                return False

            counter = 0

            with open(new_log_file,'w',encoding='utf-8') as tf:
                tf.write(log_lines[0])
                counter += 1
                for n in range(1,len(log_lines)):
                    tf.write(f"\n{log_lines[n]}")
                    counter += 1

            del log_lines

            if not exists((_metadata := f'{self.db_path}/{archive_db_name}/_metadata.txt')):
                with open(_metadata,'w',encoding='utf-8') as tf:
                    tf.write(f"{new_log_file[new_log_file.rfind('/')+1:][:-4]}|LOG|{baseline_metadata}|{counter}")
                try:
                    with open(_metadata,'w',encoding='utf-8') as tf:
                        tf.write(f"{new_log_file[new_log_file.rfind('/')+1:][:-4]}|LOG|{baseline_metadata}|{counter}")
                except UnicodeEncodeError:
                    with open(_metadata,'w',encoding='latin-1') as tf:
                        tf.write(f"{new_log_file[new_log_file.rfind('/')+1:][:-4]}|LOG|{baseline_metadata}|{counter}")
            else:
                try:
                    with open(_metadata,'a',encoding='utf-8') as tf:
                        tf.write(f"\n{new_log_path[new_log_path.rfind('/')+1:][:-4]}|LOG|{baseline_metadata}|{counter}")
                except UnicodeEncodeError:
                    with open(_metadata,'a',encoding='latin-1') as tf:
                        tf.write(f"\n{new_log_path[new_log_path.rfind('/')+1:][:-4]}|LOG|{baseline_metadata}|{counter}")
        except Exception:
            if exists(log_folder):
                if not len(listdir(log_folder)):
                    rmtree(log_folder)
                else:
                    if exists(new_log_file):
                        remove(new_log_file)

        return True


    def archive_alia_data(self, alia_path : str, archive_db_name : str) -> None:

        baseline_metadata = []

        try:
            baseline_metadata.append(getModifiedDate(alia_path)[4:])
        except Exception:
            baseline_metadata.append('<NULL>')
        try:
            baseline_metadata.append(getCreatedDate(alia_path)[4:])
        except Exception:
            baseline_metadata.append('<NULL>')
        try:
            baseline_metadata.append(md5_checksum(alia_path))
        except Exception:
            baseline_metadata.append('<NULL>')
        try:
            baseline_metadata.append(str(getSizeOfItem(alia_path)))
        except Exception:
            baseline_metadata.append('<NULL>')

        baseline_metadata = '|'.join(baseline_metadata)

        if not exists(f'{self.db_path}/{archive_db_name}/_alia_dosieroj.txt'):
            with open(f'{self.db_path}/{archive_db_name}/_alia_dosieroj.txt','w',encoding='utf-8') as tf:
                tf.write(f'{alia_path[alia_path.rfind("/")+1:]}|{baseline_metadata}')
        else:
            with open(f'{self.db_path}/{archive_db_name}/_alia_dosieroj.txt','a',encoding='utf-8') as tf:
                tf.write(f'\n{alia_path[alia_path.rfind("/")+1:]}|{baseline_metadata}')

        return None


    def archive_bin_data(self, bin_path : str, archive_db_name : str) -> bool:

        if (baseline_metadata := getBaselineMetadata(bin_path)) is None:
            return False

        with open(bin_file,'rb') as bf:
            lines = bf.readlines()

        bin_lines = lines[:]

        for n in range(len(bin_lines)):
            try:
                bin_lines[n] = bin_lines[n].decode('latin-1')
            except Exception:
                bin_lines[n] = None

        while None in bin_lines:
            bin_lines.remove(None)

        extract_texted = ()

        if len((bin_lines := tuple(bin_lines))):
            extracted_text = tuple(["".join([char for char in bin_line if char in acceptable_chars]) for bin in bin_lines])

        bin_nums = [lines[n][x] for n in range(len(lines)) for x in range(len(lines[n]))]

        del lines

        val_counter = 1 ; bin_num_order_count = []
        bin_num_order = [(current_num := bin_nums[0])]

        for n in range(1,len(bin_nums)):
            if bin_nums[n] != current_num:
                bin_num_order_count.append(val_counter)
                val_counter = 1
                bin_num_order.append(bin_nums[n])
                current_num = bin_nums[n]
            else:
                val_counter += 1

        del current_num

        if len(bin_num_order) > len(bin_num_order_count):
            bin_num_order_count.append(val_counter)
            bin_num_order.append(bin_nums[-1])

        del val_counter

        replacers = {'10':'a','12':'b','13':'c','14':'d','15':'e','16':'f','17':'g','18':'h','19':'i','20':'j','21':'k','23':'l','24':'m','25':'n','26':'o','27':'p','28':'q','29':'r','30':'s','31':'t','32':'u','34':'v','35':'w','36':'x','37':'y','38':'z','39':'A','40':'B','41':'C','42':'D','43':'E','45':'F','46':'G','47':'H','48':'I','49':'J','50':'K','51':'L','52':'M','53':'N','54':'O','56':'P','57':'Q','58':'R','59':'S','60':'T','61':'U','62':'V','63':'W','64':'X','65':'Y','67':'Z'}

        nums_keys = tuple(replacers.keys())

        lines = []

        for line in tuple([str(bin_num_order[n]) if bin_num_order_count[n] == 1 else f'{bin_num_order[n]}*{bin_num_order_count[n]}' for n in range(len(bin_num_order))]):
            for nums in nums_keys:
                line = line.replace(nums,replacers.keys())
            lines.append(line)

        del bin_num_order ; del bin_num_order_count

        lines = tuple(lines)

        simplified_lines = []

        simplified_lines.append(lines[0])

        for n in range(1,len(lines)):
            if '*' in lines[n] or '*' in simplified_lines[-1]:
                simplified_lines.append(lines[n])
            else:
                simplified_lines[-1] = f'{simplified_lines[-1]}{lines[n]}'

        lines = tuple(simplified_lines)

        simplified_lines = []

        if len(lines) % 2 == 0:
            simplified_lines = tuple([f'{lines[n]}+{lines[n+1]}' for n in range(0,len(lines),2)])
        else:
            simplified_lines = [f"{lines[n]}+{lines[n+1]}" for n in range(0,len(lines)-1,2)]
            simplified_lines.append(lines[-1])
            simplified_lines = tuple(simplified_lines)

        del lines

        val_counter = 1 ; bin_num_order_count = []
        bin_num_order = [(current_num := simplified_lines[0])]

        for n in range(1,len(simplified_lines)):
            if simplified_lines[n] != current_num:
                bin_num_order_count.append(val_counter)
                val_counter = 1
                bin_num_order.append(simplified_lines[n])
            else:
                val_counter += 1

        del simplified_lines ; del current_num

        if len(bin_num_order) > len(bin_num_order_count):
            bin_num_order_count.append(val_counter)
            bin_num_order.append(simplified_lines[-1])

        del val_counter

        abridged_lines = [str(bin_num_order[n]) if bin_num_order_count[n] == 1 else f'{bin_num_order[n]}^{bin_num_order_count[n]}' for n in range(len(bin_num_order))]
        replacers_2 = {'10':"_",'20':'-','30':'!','40':'?','50':'@','60':'#','70':'$','80':'=','90':'&'}
        chars = tuple(replacers_2.keys())

        del bin_num_order ; del bin_num_order_count

        for n in range(len(abridged_lines)):
            for char in chars:
                abridged_lines[n] = abridged_lines[n].replace(char,replacers_2[char])

        del replacers_2 ; del chars

        nums = [] ; starting_index = 0 ; starting_prefix = "" ; combo = []

        for abridged_line in (abridged_lines := tuple(abridged_lines)):
            starting_index += 1
            if '+' in abridged_line:
                starting_prefix = abridged_line[:abridged_line.find('+')+1]
                combo.append(abridged_line[abridged_line.find('+')+1:])
                break

        for n in range(starting_index,len(abridged_lines)):
            if abridged_lines[n].startswith(starting_prefix) and starting_prefix != "":
                combo.append(abridged_lines[n])
            elif starting_prefix == "":
                if '+' in abridged_lines[n]:
                    starting_prefix = abridged_lines[n][:abridged_lines[n].find('+')+1]
                    combo.append(abridged_lines[n][abridged_lines[n].find('+')+1:])
                else:
                    nums.append(abridged_lines[n])
            else:
                nums.append("%s%s" % (starting_prefix,"|".join(combo)))
                combo = []
                starting_prefix = ""
                if '+' in abridged_lines[n]:
                    combo.append(abridged_lines[n][abridged_lines[n].find('+')+1:])
                    starting_prefix = abridged_lines[n][:abridged_lines[n].find('+')+1]
                else:
                    nums.append(abridged_lines[n])

        if starting_prefix != "":
            nums.append("%s%s" % (starting_prefix,"|".join(combo)))

        del starting_prefix ; del abridged_lines ; del combo

        nums = tuple(nums)

        if not 0 in (counters := (len(extract_texted),len(nums))):
            file_name = bin_path[bin_path.rfind('/')+1:]
            nomin_kalvamortum = "%s_%s" % (file_name[:file_name.rfind('.')],file_name[file_name.rfind('.')+1:])
            del file_name
            mkdir(f'{self.db_path}/{archive_db_name}/{nomin_kalvamortum}')
            if counters[0]:
                with open(f'{self.db_path}/{archive_db_name}/{nomin_kalvamortum}/bin_extracted_text.txt','w',encoding='utf-8') as tf:
                    tf.write(extracted_text[0])
                    for n in range(1,len(extracted_text)):
                        tf.write(f'\n{extracted_text[n]}')
            del extracted_text
            if counters[1]:
                with open(f'{self.db_path}/{archive_db_name}/{nomin_kalvamortum}/bin_nums.txt','w',encoding='utf-8') as tf:
                    tf.write(nums[0])
                    for n in range(1,len(nums)):
                        tf.write(f'\n{nums[n]}')
            del nums
            if not exists((_metadata := f'{self.db_path}/{archive_db_name}/_metadata.txt')):
                try:
                    with open(_metadata,'w',encoding='utf-8') as tf:
                        tf.write(f'{nomin_kalvamortum}|BIN|{baseline_metadata}|{counters[0]}|{counters[1]}')
                except UnicodeEncodeError:
                    with open(_metadata,'w',encoding='latin-1') as tf:
                        tf.write(f'{nomin_kalvamortum}|BIN|{baseline_metadata}|{counters[0]}|{counters[1]}')
            else:
                try:
                    with open(_metadata,'a',encoding='utf-8') as tf:
                        tf.write(f'\n{nomin_kalvamortum}|BIN|{baseline_metadata}|{counters[0]}|{counters[1]}')
                except UnicodeEncodeError:
                    with open(_metadata,'a',encoding='latin-1') as tf:
                        tf.write(f'\n{nomin_kalvamortum}|BIN|{baseline_metadata}|{counters[0]}|{counters[1]}')

        return True


    def archive_doc_data(self, doc_path : str, archive_db_name : str) -> bool:

        if (baseline_metadata := getBaselineMetadata(doc_path)) is None:
            return False

        baseline_metadata = '|'.join(baseline_metadata)

        metadata_info = []

        try:
            word_doc = Document(doc_path)
            props = word_doc.core_properties
            if not (meta_item := props.title) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := props.author) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := props.subject) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := props.identifier) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := props.language) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := props.category) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := props.keywords) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := props.revision) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := props.version) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            metadata_info = tuple(metadata_info)
        except Exception:
            try:
                word_doc = docx2(doc_path)
                props = word_doc.core_properties
                if not (meta_item := props['title']) in self.null_vals: metadata_info.append(metaStr(meta_item))
                else: metadata_info.append("<NULL>")
                if not (meta_item := props["creator"]) in self.null_vals: metadata_info.append(metaStr(meta_item))
                else: metadata_info.append("<NULL>")
                if not (meta_item := props["subject"]) in self.null_vals: metadata_info.append(metaStr(meta_item))
                else: metadata_info.append("<NULL>")
                metadata_info.append("<NULL>") # unable to determine indentifier
                metadata_info.append("<NULL>") # unable to determine language
                metadata_info.append("<NULL>") # unable to determine category
                if not (meta_item := props["keywords"]) in self.null_vals: metadata_info.append(metaStr(meta_item))
                else: metadata_info.append("<NULL>")
                if not (meta_item := props["revision"]) in self.null_vals: metadata_info.append(metaStr(meta_item))
                else: metadata_info.append("<NULL>")
                metadata_info.append("<NULL>") # unable to determine version
            except Exception:
                pass

        del props
        try: del temp_str
        except NameError: pass

        mkdir((doc_folder := f'{self.db_path}/{archive_db_name}/{doc_path[doc_path.rfind("/")+1:doc_path.rfind(".")]}_{doc_path[doc_path.rfind(".")+1:]}'))
        mkdir((temp_folder := f'{doc_folder}/_temp_images'))

        if not len(metadata_info):
            with open(f'{doc_folder}/doc_metadata.txt','w',encoding='utf-8') as tf:
                tf.write("UNABLE TO EXTRACT METADATA")
        else:
            forcedTxtFileWrite(f"{doc_folder}/doc_metadata.txt",metadata_info)

        del metadata_info

        try:
            with docx2(doc_path,temp_folder) as doc_content:
                doc_text = doc_content.text
            while '\n\n' in doc_text:
                doc_text = doc_text.replace('\n\n','\n')
            doc_text = doc_text.split('\n')
            for n in range(len(doc_text)):
                while '  ' in doc_text[n]:
                    doc_text[n] = doc_text[n].replace('  ',' ')
                doc_text[n] = doc_text[n].replace('\t','')
                doc_text[n] = doc_text[n].strip()
            if len((doc_text := tuple(doc_text))):
                with open(f'{doc_folder}/doc_extracted_text.txt','w',encoding='utf-8') as tf:
                    tf.write(doc_text[0])
                    for n in range(1,len(doc_text)):
                        tf.write(f"\n{doc_text[n]}")
            else:
                with open(f'\n{doc_folder}/doc_extracted_text.txt','w',encoding='utf-8') as tf:
                    pass
        except Exception:
            with open(f'{doc_folder}/doc_extracted_text.txt','w',encoding='utf-8') as tf:
                tf.write("UNABLE TO EXTRACT TEXT")

        try: del doc_text
        except NameError: pass

        if len((temp_images := tuple(listdir(temp_folder)))):
            with open(f'{doc_folder}/image_histogram_data.txt','w',encoding='utf-8') as tf:
                tf.write(temp_images[0])
                if not (histo_ratio := self.getImageInformation(f'{temp_folder}/{temp_images[0]}')) is None:
                    for num in histo_ratio:
                        tf.write(f'\n{num}')
                    try: entropy_val = round(Image.open(f'{temp_folder}/{temp_images[0]}').entropy(),8)
                    except Exception: entropy_val = 0
                    tf.write(f"\n{entropy_val}")
                else:
                    tf.write("\nNO DATA")
                for n in range(1,len(temp_images)):
                    tf.write(f"\n{temp_images[n]}")
                    if not (histo_ratio := self.getImageInformation(f'{temp_folder}/{temp_images[n]}')) is None:
                        for num in histo_ratio:
                            tf.write(f"\n{num}")
                        try: entropy_val = round(Image.open(f'{temp_folder}/{temp_images[n]}').entropy(),8)
                        except Exception: entropy_val = 0
                        tf.write(f"\n{entropy_val}")
                    else:
                        tf.write("\nNO DATA")

        try:
            remove(temp_folder)
        except Exception:
            rmtree(temp_folder)

        counters = [0,0]

        if exists(f'{doc_folder}/doc_extracted_text.txt'):
            with open(f'{doc_folder}/doc_extracted_text.txt','r',encoding='utf-8') as tf:
                while True:
                    if not (line := tf.readline()):
                        break
                    counters[0] += 1
        if exists(f'{doc_folder}/image_histogram_data.txt'):
            with open(f'{doc_folder}/image_histogram_data.txt','r',encoding='utf-8') as tf:
                while True:
                    if not (line := tf.readline()):
                        break
                    counters[1] += 1

        if not exists((_metadata := f'{self.db_path}/{archive_db_name}/_metadata.txt')):
            try:
                with open(_metadata,'w',encoding='utf-8') as tf:
                    tf.write(f'{doc_path[doc_path.rfind("/")+1:doc_path.rfind(".")]}_{doc_path[doc_path.rfind(".")+1:]}|DOC|{baseline_metadata}|{counters[0]}|{counters[1]}')
            except UnicodeEncodeError:
                with open(_metadata,'w',encoding='latin-1') as tf:
                    tf.write(f'{doc_path[doc_path.rfind("/")+1:doc_path.rfind(".")]}_{doc_path[doc_path.rfind(".")+1:]}|DOC|{baseline_metadata}|{counters[0]}|{counters[1]}')
        else:
            try:
                with open(_metadata,'a',encoding='utf-8') as tf:
                    tf.write(f'\n{doc_path[doc_path.rfind("/")+1:doc_path.rfind(".")]}_{doc_path[doc_path.rfind(".")+1:]}|DOC|{baseline_metadata}|{counters[0]}|{counters[1]}')
            except UnicodeEncodeError:
                with open(_metadata,'a',encoding='latin-1') as tf:
                    tf.write(f'\n{doc_path[doc_path.rfind("/")+1:doc_path.rfind(".")]}_{doc_path[doc_path.rfind(".")+1:]}|DOC|{baseline_metadata}|{counters[0]}|{counters[1]}')

        return True


    def archive_pdf_data(self, pdf_path : str, archive_db_name : str) -> bool:

        if (baseline_metadata := getBaselineMetadata(pdf_path)) is None:
            return False

        baseline_metadata = '|'.join(baseline_metadata)

        try:
            reader = PdfReader(pdf_path,strict=False)
        except Exception:
            return False
        metadata_info = []
        if not (meta_pdf := reader.metadata) is None:
            if not (meta_item := meta_pdf.title) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := meta_pdf.author) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append("<NULL>")
            if not (meta_item := meta_pdf.creator) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append('<NULL>')
            if not (meta_item := meta_pdf.producer) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append('<NULL>')
            if not (meta_item := meta_pdf.subject) in self.null_vals: metadata_info.append(metaStr(meta_item))
            else: metadata_info.append('<NULL>')
            del meta_item
        else:
            metadata_info = ['<NULL>' for n in range(5)]

        mkdir((pdf_folder := f'{self.db_path}/{archive_db_name}/{pdf_path[pdf_path.rfind("/")+1:pdf_path.rfind(".")]}_{pdf_path[pdf_path.rfind(".")+1:]}'))

        forcedTxtFileWrite(f"{pdf_folder}/pdf_metadata.txt",metadata_info)

        del metadata_info

        # Technically, you could create a PDF with more pages than this; however,
        # unless you are trying to compile vast amounts of human knowledge into
        # a single PDF file, this limit will never be reached for practical purposes.
        # So, 4,294,967,296 should be considered a hard cap.

        extracted_text_path = f"{pdf_folder}/pdf_extracted_text.txt"

        for n in range(4_294_967_296):
            try:
                pdf_info = reader.pages[n]
            except Exception:
                # All pages have been iterated or unable to be read.
                break
            if not (txt := pdf_info.extract_text()) in self.null_vals:
                while '\n\n' in txt:
                    txt = txt.replace('\n\n','\n')
                txt = txt.split('\n')
                for n in range(len(txt)):
                    while '  ' in txt[n]:
                        txt[n] = txt[n].replace('  ',' ')
                    txt[n] = txt[n].strip()
                txt = tuple(txt)
                if not exists(extracted_text_path):
                    with open(extracted_text_path,"w",encoding='utf-8') as tf:
                        tf.write(txt[0])
                        for x in range(1,len(txt)):
                            tf.write(f'\n{txt[x]}')
                else:
                    with open(extracted_text_path,"a",encoding='utf-8') as tf:
                        for line in txt:
                            tf.write(f'\n{line}')
            try:
                for count,image_file_object in enumerate(pdf_info.images):
                    with open((temp_image_file := f'{pdf_folder}/{count}{image_file_object.name}'),'wb') as fp:
                        fp.write(image_file_object.data)
                    if (histo_info := self.getImageInformation(temp_image_file)):
                        if not exists((image_histogram_data := f"{pdf_folder}/image_histogram_data.txt")):
                            with open(image_histogram_data,'w',encoding='utf-8') as tf:
                                tf.write(f"{count}{image_file_object.name}")
                                for line in histo_info:
                                    tf.write(f'\n{line}')
                                try: entropy_val = round(Image.open(temp_image_file).entropy(),8)
                                except Exception: entropy_val = 0
                                tf.write(f"\n{entropy_val}")
                        else:
                            with open(image_histogram_data,'a',encoding='utf-8') as tf:
                                tf.write(f"\n{count}{image_file_object.name}")
                                for line in histo_info:
                                    tf.write(f'\n{line}')
                                try: entropy_val = round(Image.open(temp_image_file).entropy(),8)
                                except Exception: entropy_val = 0
                                tf.write(f'\n{entropy_val}')
                    else:
                        if not exists((image_histogram_data := f"{pdf_folder}/image_histogram_data.txt")):
                            with open(image_histogram_data,'w',encoding='utf-8') as tf:
                                tf.write(f"{count}{image_file_object.name}\nNO DATA")
                        else:
                            with open(image_histogram_data,'a',encoding='utf-8') as tf:
                                tf.write(f"\n{count}{image_file_object.name}\nNO DATA")
                    remove(temp_image_file)
            except Exception:
                try:
                    remove(temp_image_file)
                except Exception:
                    pass

        try: del txt
        except NameError: pass
        try: del temp_folder
        except NameError: pass
        try: del img_info
        except NameError: pass
        try: del image_histogram_data
        except NameError: pass

        counters = [0,0]

        if exists(f'{pdf_folder}/pdf_extracted_text.txt'):
            with open(f'{pdf_folder}/pdf_extracted_text.txt','r',encoding='utf-8') as tf:
                while True:
                    if not (line := tf.readline()):
                        break
                    counters[0] += 1
            if counters[0] == 1:
                # This prevents PDFs that are forms from being processed.
                if line.startswith('Please wait... If this message is not eventually replaced by the proper contents of the document, your PDF viewer may not be able to display this type of document.'):
                    rmtree(pdf_folder)
                    return False
        if exists(f'{pdf_folder}/image_histogram_data.txt'):
            with open(f'{pdf_folder}/image_histogram_data.txt','r',encoding='utf-8') as tf:
                while True:
                    if not (line := tf.readline()):
                        break
                    counters[1] += 1

        if not exists((_metadata := f'{self.db_path}/{archive_db_name}/_metadata.txt')):
            try:
                with open(_metadata,'w',encoding='utf-8') as tf:
                    tf.write(f'{pdf_path[pdf_path.rfind("/")+1:pdf_path.rfind(".")]}_{pdf_path[pdf_path.rfind(".")+1:]}|PDF|{baseline_metadata}|{counters[0]}|{counters[1]}')
            except UnicodeEncodeError:
                with open(_metadata,'w',encoding='latin-1') as tf:
                    tf.write(f'{pdf_path[pdf_path.rfind("/")+1:pdf_path.rfind(".")]}_{pdf_path[pdf_path.rfind(".")+1:]}|PDF|{baseline_metadata}|{counters[0]}|{counters[1]}')
        else:
            try:
                with open(_metadata,'a',encoding='utf-8') as tf:
                    tf.write(f'\n{pdf_path[pdf_path.rfind("/")+1:pdf_path.rfind(".")]}_{pdf_path[pdf_path.rfind(".")+1:]}|PDF|{baseline_metadata}|{counters[0]}|{counters[1]}')
            except UnicodeEncodeError:
                with open(_metadata,'a',encoding='latin-1') as tf:
                    tf.write(f'\n{pdf_path[pdf_path.rfind("/")+1:pdf_path.rfind(".")]}_{pdf_path[pdf_path.rfind(".")+1:]}|PDF|{baseline_metadata}|{counters[0]}|{counters[1]}')

        return True


    def archive_shp_data(self, shp_path : str, archive_db_name : str) -> bool:

        if (baseline_metadata := getBaselineMetadata(shp_path)) is None:
            return False

        baseline_metadata = '|'.join(baseline_metadata)

        redundant_fields = {'created_user','created_date','last_edited_user','last_edited_date','shape','annotation class id','symbol id','element'}
        # Yes, this is weirdly necessary.
        sql_keywords_set = set((sql_keywords := ('add','add constraint','all','alter','alter column','alter table','and','any','as','asc','backup database','between','case','check','column','constraint','create','create database','create index','create or replace view','create table','create procedure','create unique index',' create view','database','default','delete','desc','distinct','drop','drop column','drop constraint','drop database','drop default','drop index','drop table','drop view','exec','exists','foreign key','from','full outer join','group by','having','in','index','inner join','insert into','insert into select','is null','is not null','join','left join','like','limit','not','not null','or','order by','outer join','primary key','procedure','right join','rownum','select','select distinct','select into','select top','set','table','top','truncate table','union','union all','unique','update','values','view','where')))

        arcpy.env.workspace = shp_path[:shp_path.rfind("/")]

        shapefile_name = shp_path[shp_path.rfind("/")+1:]

        item_info = {} ; oid_name = None
        try:
            for field in arcpy.ListFields(shapefile_name,field_type='OID'):
                oid_name = field.name[:]
                break
        except Exception:
            # Shapefile cannot be read via ArcPy for unknown reasons.
            return False
        if oid_name is None:
            return False
        fields = [field.name for field in tuple(arcpy.ListFields(shapefile_name)) if not field.name.lower() in redundant_fields]
        fields.remove(oid_name)
        fields = sorted(fields)
        fields.insert(0,oid_name)
        # prevent a weird bug where arcpy thinks a field name matching a SQL keyword is
        # actually an SQL query despite documentation implying this is not
        # supposed to happen.
        sql_fields = []
        for field in fields:
            temp_field = field.lower()
            if temp_field in sql_keywords_set:
                sql_fields.append(field)
                fields.remove(field)
            else:
                for sql_keyword in sql_keywords:
                    if f" {sql_keyword} " in temp_field or temp_field.startswith(f"{sql_keyword} ") or temp_field.endswith(f" {sql_keyword}"):
                        sql_fields.append(field)
                        fields.remove(field)
                        break
        try: del temp_field
        except NameError: pass
        if not len(sql_fields):
            ranger = range(1,len(fields))
            for row in arcpy.da.SearchCursor(shapefile_name,fields):
                temp_list = []
                for item in [row[n] for n in ranger]:
                    if item in self.null_vals:
                        temp_list.append("<Null>")
                    elif item == '<Null>':
                        temp_list.append('"<Null>"')
                    else:
                        temp_item = str(item).replace("\n"," ")
                        temp_item = temp_item.rstrip('\n')
                        temp_item = temp_item.strip()
                        while '  ' in temp_item:
                            temp_item = temp_item.replace('  ',' ')
                        if temp_item == '':
                            temp_list.append("<Null>")
                        else:
                            temp_list.append(temp_item)
                item_info[row[0]] = '|'.join(temp_list)
        else:
            arcpy.env.overwriteOutput = True
            arcpy.management.CopyFeatures(f'{arcpy.env.workspace}/{shapefile_name}',(temp_shp := f'{self.db_path}/{archive_db_name}/{shapefile_name}'))
            arcpy.env.overwriteOutput = False
            alter_fields = fields[:]
            for field in arcpy.ListFields(temp_shp):
                if not field.name in fields and not field.name.lower() in redundant_fields:
                    alter_fields.append(field.name)
            alter_fields = sorted(alter_fields)
            fields = sorted(fields + sql_fields)
            ranger = range(1,len(fields))
            for row in arcpy.da.SearchCursor(temp_shp,alter_fields):
                temp_list = []
                for item in [row[n] for n in ranger]:
                    if item in self.null_vals:
                        temp_list.append("<Null>")
                    elif item == '<Null>':
                        temp_list.append('"<Null>"')
                    else:
                        temp_item = str(item).replace("\n"," ")
                        temp_item = temp_item.rstrip('\n')
                        temp_item = temp_item.strip()
                        while '  ' in temp_item:
                            temp_item = temp_item.replace('  ',' ')
                        if temp_item.strip() == '':
                            temp_list.append('<Null>')
                        else:
                            temp_list.append(temp_item)
                item_info[row[0]] = '|'.join(temp_list)
            arcpy.management.Delete(temp_shp)
        if not exists((shp_folder := f'{self.db_path}/{archive_db_name}/_shp_files')):
            mkdir(shp_folder)
        with open(f'{shp_folder}/{shapefile_name[:shapefile_name.rfind(".")]}_{shapefile_name[shapefile_name.rfind(".")+1:]}.txt','w',encoding='utf-8') as tf:
            tf.write(r'|'.join(fields[1:]))
            counter = 0
            for oid in tuple(sorted(item_info.keys())):
                tf.write(f'\n{item_info[oid]}')
                counter += 1
            counter += 1

        if not exists((_metadata := f'{self.db_path}/{archive_db_name}/_metadata.txt')):
            try:
                with open(_metadata,'w',encoding='utf-8') as tf:
                    tf.write(f"{shapefile_name[:shapefile_name.rfind('.')]}_{shapefile_name[shapefile_name.rfind('.')+1:]}|SHP|{baseline_metadata}|{counter}")
            except UnicodeEncodeError:
                with open(_metadata,'w',encoding='latin-1') as tf:
                    tf.write(f"{shapefile_name[:shapefile_name.rfind('.')]}_{shapefile_name[shapefile_name.rfind('.')+1:]}|SHP|{baseline_metadata}|{counter}")
        else:
            try:
                with open(_metadata,'a',encoding='utf-8') as tf:
                    tf.write(f"\n{shapefile_name[:shapefile_name.rfind('.')]}_{shapefile_name[shapefile_name.rfind('.')+1:]}|SHP|{baseline_metadata}|{counter}")
            except UnicodeEncodeError:
                with open(_metadata,'a',encoding='latin-1') as tf:
                    tf.write(f"\n{shapefile_name[:shapefile_name.rfind('.')]}_{shapefile_name[shapefile_name.rfind('.')+1:]}|SHP|{baseline_metadata}|{counter}")

        try: gis_object_type = arcpy.da.Describe(shp_path)['shapeType']
        except Exception: gis_object_type = 'UNKNOWN'

        if not isinstance(gis_object_type,str):
            gis_object_type = 'UNKNOWN'

        if not exists((_gis_object_type_ref := f'{self.db_path}/{archive_db_name}/_gis_object_type_ref.txt')):
            with open(_gis_object_type_ref,'w',encoding='utf-8') as tf:
                tf.write(f"{shapefile_name[:shapefile_name.rfind('.')]}_{shapefile_name[shapefile_name.rfind('.')+1:]}|SHP|{gis_object_type}")
        else:
            with open(_gis_object_type_ref,'a',encoding='utf-8') as tf:
                tf.write(f"\n{shapefile_name[:shapefile_name.rfind('.')]}_{shapefile_name[shapefile_name.rfind('.')+1:]}|SHP|{gis_object_type}")

        return True


    def archive_gdb_data(self, gdb_path : str, archive_db_name : str) -> bool:

        # Views, Relationship Classes, Mosaic Datasets, Raster Datasets,
        # Trajectory Datasets, Catalog Datasets, and Oriented Imagery Datasets
        # are ignored.

        try:
            gdb_files = {}
            for gdb_item in tuple(listdir(gdb_path)):
                if not gdb_item.lower().endswith('.lock'):
                    if (item_size := getSizeOfItem(f"{gdb_path}/{gdb_item}")) is None:
                        return False
                    gdb_files[gdb_item] = (getModifiedDate(f'{gdb_path}/{gdb_item}')[4:],getCreatedDate(f'{gdb_path}/{gdb_item}')[4:],item_size)
            del item_size
        except Exception:
            return False

        mkdir((output_subfolder := f'{self.db_path}/{archive_db_name}/{gdb_path[gdb_path.rfind("/")+1:gdb_path.rfind(".")]}_{gdb_path[gdb_path.rfind(".")+1:]}'))

        arcpy.env.workspace = gdb_path[:]

        redundant_fields = {'created_user','created_date','last_edited_user','last_edited_date','shape','annotation class id','symbol id','element'}
        # Yes, this is weirdly necessary.
        sql_keywords_set = set((sql_keywords := ('add','add constraint','all','alter','alter column','alter table','and','any','as','asc','backup database','between','case','check','column','constraint','create','create database','create index','create or replace view','create table','create procedure','create unique index',' create view','database','default','delete','desc','distinct','drop','drop column','drop constraint','drop database','drop default','drop index','drop table','drop view','exec','exists','foreign key','from','full outer join','group by','having','in','index','inner join','insert into','insert into select','is null','is not null','join','left join','like','limit','not','not null','or','order by','outer join','primary key','procedure','right join','rownum','select','select distinct','select into','select top','set','table','top','truncate table','union','union all','unique','update','values','view','where')))

        object_counters = []

        def processGDBEntity(entity_name : str, dataset_name : str = '') -> str:

            if dataset_name != '':
                # $ is used to denote a separator and indicate the item is
                # within a dataset within a file geodatabase. You normally
                # cannot use non-alphanumeric characters such as $ to name
                # datasets in ArcGIS Pro.
                dataset_name = f'{dataset_name}$'

            item_info = {} ; oid_name = None
            try:
                for field in arcpy.ListFields(entity_name,field_type='OID'):
                    oid_name = field.name[:]
                    break
            except Exception:
                # Item cannot be read via ArcPy for unknown reasons.
                return False
            if oid_name is None:
                return False
            fields = [field.name for field in tuple(arcpy.ListFields(entity_name)) if not field.name.lower() in redundant_fields]
            fields.remove(oid_name)
            fields = sorted(fields)
            fields.insert(0,oid_name)
            # prevent a weird bug where arcpy thinks a field name matching a SQL keyword is
            # actually an SQL query despite documentation implying this is not
            # supposed to happen.
            sql_fields = []
            for field in fields:
                temp_field = field.lower()
                if temp_field in sql_keywords_set:
                    sql_fields.append(field)
                    fields.remove(field)
                else:
                    for sql_keyword in sql_keywords:
                        if f" {sql_keyword} " in temp_field or temp_field.startswith(f"{sql_keyword} ") or temp_field.endswith(f" {sql_keyword}"):
                            sql_fields.append(field)
                            fields.remove(field)
                            break
            try: del temp_field
            except NameError: pass
            if not len(sql_fields):
                ranger = range(1,len(fields))
                for row in arcpy.da.SearchCursor(entity_name,fields):
                    temp_list = []
                    for item in [row[n] for n in ranger]:
                        if item in self.null_vals:
                            temp_list.append("<Null>")
                        elif item == '<Null>':
                            temp_list.append('"<Null>"')
                        else:
                            temp_item = str(item).replace("\n"," ")
                            temp_item = temp_item.rstrip('\n')
                            temp_item = temp_item.strip()
                            while '  ' in temp_item:
                                temp_item = temp_item.replace('  ',' ')
                            temp_list.append(temp_item)
                    item_info[row[0]] = '|'.join(temp_list)
            else:
                if not exists((temp_gdb := f'{self.db_path}/{archive_db_name}/TeMp_FiLeGeOdAtAbAsE_6789_10.gdb')):
                    arcpy.management.CreateFileGDB(f'{self.db_path}/{archive_db_name}','TeMp_FiLeGeOdAtAbAsE_6789_10','CURRENT')
                arcpy.env.overwriteOutput = True
                arcpy.management.Copy(f'{arcpy.env.workspace}/{entity_name}',f'{temp_gdb}/{entity_name}')
                arcpy.env.overwriteOutput = False
                alter_fields = fields[:]
                for field in arcpy.ListFields(f'{temp_gdb}/{entity_name}'):
                    if not field.name in fields and not field.name.lower() in redundant_fields:
                        alter_fields.append(field.name)
                fields = fields + sql_fields
                ranger = range(1,len(fields))
                for row in arcpy.da.SearchCursor(f'{temp_gdb}/{entity_name}',alter_fields):
                    temp_list = []
                    for item in [row[n] for n in ranger]:
                        if item in self.null_vals:
                            temp_list.append("<Null>")
                        elif item == '<Null>':
                            temp_list.append('"<Null>"')
                        else:
                            temp_item = str(item).replace("\n"," ")
                            temp_item = temp_item.rstrip('\n')
                            temp_item = temp_item.strip()
                            while '  ' in temp_item:
                                temp_item = temp_item.replace('  ',' ')
                            if temp_item == '':
                                temp_list.append("<Null>")
                            else:
                                temp_list.append(temp_item)
                    item_info[row[0]] = '|'.join(temp_list)
            with open(f'{output_subfolder}/{dataset_name}{entity_name}.txt','w',encoding='utf-8') as tf:
                tf.write(r'|'.join(fields[1:]))
                counter = 0
                for oid in tuple(sorted(item_info.keys())):
                    tf.write(f'\n{item_info[oid]}')
                    counter += 1
                counter += 1
            return f'{dataset_name}{entity_name} {counter}'

        gis_items_type = []

        for f_t in ('Point','Polyline','Polygon','Annotation'):
            if not (list_feature_classes := arcpy.ListFeatureClasses(feature_type=f_t)) is None:
                for fc in list_feature_classes:
                    gis_items_type.append(f"{fc}|{ft}")
                    object_counters.append(processGDBEntity(fc))

        if not (list_tables := arcpy.ListTables()) is None:
            for table in list_tables:
                gis_items_type.append(f'{table}|Table')
                object_counters.append(processGDBEntity(table))

        for dataset in tuple(arcpy.ListDatasets()):
            arcpy.env.workspace = f'{gdb_path}/{dataset}'
            for f_t in ('Point','Polyline','Polygon','Annotation'):
                if not (list_feature_classes := arcpy.ListFeatureClasses(feature_type=f_t)) is None:
                    for fc in list_feature_classes:
                        gis_items_type.append(f"{dataset}${fc}|{f_t}")
                        object_counters.append(processGDBEntity(fc,dataset))
            if not (list_tables := arcpy.ListTables()) is None:
                for table in arcpy.ListTables():
                    gis_items_type.append(f"{dataset}${table}|Table")
                    object_counters.append(processGDBEntity(table,dataset))

        if not len(object_counters):
            rmtree(output_subfolder)
            return False

        gis_items_type = tuple(gis_items_type)

        try:
            object_counters = '|'.join(sorted(object_counters))
        except TypeError:
            # implies a file geodatabase with empty items
            object_counters = "<|NONE|>"
        if object_counters != '<|NONE|>':
            with open(f'{self.db_path}/{archive_db_name}/{gdb_path[gdb_path.rfind("/")+1:gdb_path.rfind(".")]}_{gdb_path[gdb_path.rfind(".")+1:]}_item_types.txt','w',encoding='utf-8') as tf:
                tf.write(gis_items_type[0])
                for n in range(1,len(gis_items_type)):
                    tf.write(f'\n{gis_items_type[n]}')
        else:
            with open(f'{self.db_path}/{archive_db_name}/{gdb_path[gdb_path.rfind("/")+1:gdb_path.rfind(".")]}_{gdb_path[gdb_path.rfind(".")+1:]}_item_types.txt','w',encoding='utf-8') as tf:
                pass
        try:
            with open(f'{self.db_path}/{archive_db_name}/{gdb_path[gdb_path.rfind("/")+1:gdb_path.rfind(".")]}_{gdb_path[gdb_path.rfind(".")+1:]}_metadata.txt','w',encoding='utf-8') as tf:
                gdb_items = tuple(gdb_files.keys())
                tf.write(f'{object_counters}\n{gdb_items[0]}|{gdb_files[gdb_items[0]][0]}|{gdb_files[gdb_items[0]][1]}|{gdb_files[gdb_items[0]][2]}')
                for n in range(1,len(gdb_items)):
                    tf.write(f"\n{gdb_items[n]}|{gdb_files[gdb_items[n]][0]}|{gdb_files[gdb_items[n]][1]}|{gdb_files[gdb_items[n]][2]}")
        except UnicodeEncodeError:
            with open(f'{self.db_path}/{archive_db_name}/{gdb_path[gdb_path.rfind("/")+1:gdb_path.rfind(".")]}_{gdb_path[gdb_path.rfind(".")+1:]}_metadata.txt','w',encoding='latin-1') as tf:
                gdb_items = tuple(gdb_files.keys())
                tf.write(f'{object_counters}\n{gdb_items[0]}|{gdb_files[gdb_items[0]][0]}|{gdb_files[gdb_items[0]][1]}|{gdb_files[gdb_items[0]][2]}')
                for n in range(1,len(gdb_items)):
                    tf.write(f"\n{gdb_items[n]}|{gdb_files[gdb_items[n]][0]}|{gdb_files[gdb_items[n]][1]}|{gdb_files[gdb_items[n]][2]}")

        return True


    def archive_geojson_data(self, geojson_path : str, archive_db_name : str) -> bool:
        '''
        Both geojson and GIS-related json files.
        '''

        if (baseline_metadata := getBaselineMetadata(geojson_path)) is None:
            return False

        baseline_metadata = '|'.join(baseline_metadata)

        animated_image = False

        try:
            with open(geojson_path,'r') as geojson_file:
                geojson_data = geojson.load(geojson_file)
        except Exception:
            return False

        geojson_info = {} ; counter = 0 ; valid_gis_types = {"Point","LineString","Polygon","MultiPoint","MultiLineString","MultiPolygon","GeometryCollection"}

        try:
            for instance in geojson_data['features']:
                if not (gis_type := instance['type']) in valid_gis_types:
                    gis_type = "UNKNOWN"
                geojson_info[counter] = {"geotype":gis_type,"coordinates":[],"fields":[],"properties":[]}
                if "coordinates" in instance['geometry'].keys():
                    geojson_info[counter]['coordinates'] = tuple(sorted(instance['geometry']['coordinates']))
                else:
                    geojson_info[counter]['coordinates'] = None
                for item in instance["properties"].keys():
                    geojson_info[counter]["fields"].append(item)
                    geojson_info[counter]["properties"].append(instance['properties'][item])
                geojson_info[counter]['fields'] = tuple(geojson_info[counter]['fields'])
                geojson_info[counter]['properties'] = tuple(geojson_info[counter]['properties'])
                counter += 1
        except Exception:
            return False

        del geojson_data

        geojson_groupings = {}

        for num in tuple(geojson_info.keys()):
            fields_properties = {geojson_info[num]['fields'][n] : geojson_info[num]['properties'][n] for n in range(len(geojson_info[num]['fields']))}
            sorted_fields = [] ; sorted_properties = []
            for field in tuple(sorted(fields_properties.keys())):
                sorted_fields.append(field)
                if (current_property := fields_properties[field]) in self.null_vals:
                    current_property = "<Null>"
                elif current_property == "<Null>":
                    current_property = '"<Null>"'
                else:
                    current_property = current_property.replace('\n','').strip()
                    while '  ' in current_property:
                        current_property = current_property.replace('  ',' ')
                    if current_property in (' ',''):
                        current_property = "<Null>"
                sorted_properties.append(current_property)
            if not (current_geotype := geojson_info[num]['geotype']) in geojson_groupings.keys():
                geojson_groupings[current_geotype] = {"|".join(sorted_fields):["|".join(sorted_properties),str(geojson_info[num]['coordinates']).replace(' ','')]}
            elif (fields_str := "|".join(sorted_fields)) in geojson_groupings[current_geotype].keys():
                geojson_groupings[current_geotype][fields_str].append(("|".join(sorted_properties),str(geojson_info[num]['coordinates']).replace(' ','')))
            else:
                geojson_groupings[current_geotype][fields_str] = [("|".join(sorted_properties),str(geojson_info[num]['coordinates']).replace(' ',''))]

        try: del sorted_fields ; del sorted_properties ; del fields_properties ; current_property ; del current_geotype
        except NameError: pass
        try: del fields_str
        except NameError: pass

        for geotype in tuple(geojson_groupings.keys()):
            for field_str in tuple(geojson_groupings[geotype].keys()):
                geojson_groupings[geotype][field_str] = tuple(sorted(geojson_groupings[geotype][field_str]))

        geojson_data = []

        for geotype in tuple(sorted(geojson_groupings.keys())):
            geojson_data.append(geotype)
            for field_str in tuple(sorted(geojson_groupings[geotype].keys())):
                geojson_data.append(field_str)
                for instance in tuple(geojson_groupings[geotype][field_str]):
                    geojson_data.append(instance[0])
                    geojson_data.append(instance[1])

        del geojson_groupings

        counter = len((geojson_data := tuple(geojson_data)))

        output_name = f'{geojson_path[geojson_path.rfind("/")+1:geojson_path.rfind(".")]}_{geojson_path[geojson_path.rfind(".")+1:]}'

        if not exists(f"{self.db_path}/{archive_db_name}/_geojson_files"):
            mkdir(f"{self.db_path}/{archive_db_name}/_geojson_files")

        with open(f"{self.db_path}/{archive_db_name}/_geojson_files/{output_name}.txt","w",encoding="utf-8") as tf:
            tf.write(geojson_data[0])
            for n in range(1,len(geojson_data)):
                tf.write(f'\n{geojson_data[n]}')

        if not exists((_metadata := f'{self.db_path}/{archive_db_name}/_metadata.txt')):
            try:
                with open(_metadata,'w',encoding='utf-8') as tf:
                    tf.write(f'{output_name}|GEOJSON|{baseline_metadata}|{counter}')
            except UnicodeEncodeError:
                with open(_metadata,'w',encoding='latin-1') as tf:
                    tf.write(f'{output_name}|GEOJSON|{baseline_metadata}|{counter}')
        else:
            try:
                with open(_metadata,'a',encoding='utf-8') as tf:
                    tf.write(f'\n{output_name}|GEOJSON|{baseline_metadata}|{counter}')
            except UnicodeEncodeError:
                with open(_metadata,'a',encoding='latin-1') as tf:
                    tf.write(f'\n{output_name}|GEOJSON|{baseline_metadata}|{counter}')

        return True


    def archive_img_data(self, image_path : str, archive_db_name : str) -> bool:

        if (baseline_metadata := getBaselineMetadata(image_path)) is None:
            return False

        baseline_metadata = '|'.join(baseline_metadata)

        animated_image = False

        # Works for: sequenced png, apng, sequenced gif, and sequenced webp.
        try:
            img = Image.open(image_path)
            img.seek(1)
            img.close()
            animated_image = True
        except Exception:
            try:
                img.close()
            except Exception:
                pass

        if animated_image:
            if not exists((img_folder := f'{self.db_path}/{archive_db_name}/_images')):
                mkdir(img_folder)
            img_seq = Image.open(image_path)
            img_seq.seek(1)
            img_seq.save(f'{img_folder}/temp.png')
            txt_name_path = f'{img_folder}/{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]}.txt'
            try:
                if (histo_ratio := self.getImageInformation(f'{img_folder}/temp.png')):
                    with open(txt_name_path,'w',encoding='utf-8') as tf:
                        tf.write(histo_ratio[0])
                        if exists((firstline_images := f'{self.db_path}/{archive_db_name}/_firstline_image_files.txt')):
                            with open(firstline_images,'a',encoding='utf-8') as f:
                                f.write(f'\n{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]} {histo_ratio[0]}')
                        else:
                            with open(firstline_images,'w',encoding='utf-8') as f:
                                f.write(f'{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]} {histo_ratio[0]}')
                        counter = 1
                        for n in range(1,len(histo_ratio)):
                            tf.write(f'\n{histo_ratio[n]}')
                            counter += 1
                    remove(f'{img_folder}/temp.png')
                    for i in range(1,img_seq.n_frames-1):
                        img_seq.seek(i+1)
                        img_seq.save(f'{img_folder}/temp.png')
                        if (histo_ratio := self.getImageInformation(f'{img_folder}/temp.png')):
                            with open(txt_name_path,'a',encoding='utf-8') as tf:
                                for val in histo_ratio:
                                    tf.write(f'\n{val}')
                                    counter += 1
                        remove(f'{img_folder}/temp.png')
                else:
                    if len(listdir(img_folder)) == 1:
                        try:
                            remove(img_folder)
                        except Exception:
                            rmtree(img_folder)
                    else:
                        try:
                            img_seq.close()
                        except Exception:
                            pass
                        remove(f'{img_folder}/temp.png')
                    return False
            except Exception:
                # Missing frame or corrupted.
                if not len(listdir(img_folder)):
                    remove(img_folder)
                elif exists(f'{img_folder}/{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]}.txt'):
                    remove(f'{img_folder}/{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]}.txt')
                if exists(f'{img_folder}/temp.png'):
                    try:
                        img_seq.close()
                    except Exception:
                        pass
                    remove(f'{img_folder}/temp.png')
                return False
            img_seq.close()
        elif (histo_ratio := self.getImageInformation(image_path)):
            if not exists((img_folder := f'{self.db_path}/{archive_db_name}/_images')):
                mkdir(img_folder)
            with open(f'{img_folder}/{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]}.txt','w',encoding='utf-8') as tf:
                tf.write(histo_ratio[0])
                if exists((firstline_images := f'{self.db_path}/{archive_db_name}/_firstline_image_files.txt')):
                    with open(firstline_images,'a',encoding='utf-8') as f:
                        f.write(f'\n{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]} {histo_ratio[0]}')
                else:
                    with open(firstline_images,'w',encoding='utf-8') as f:
                        f.write(f'{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]} {histo_ratio[0]}')
                counter = 1
                for n in range(1,len(histo_ratio)):
                    tf.write(f'\n{histo_ratio[n]}')
                    counter += 1
        else:
            return False

        del histo_ratio

        try: del img_folder
        except NameError: pass

        if not exists((_metadata := f'{self.db_path}/{archive_db_name}/_metadata.txt')):
            try:
                with open(_metadata,'w',encoding='utf-8') as tf:
                    tf.write(f'{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]}|IMG|{baseline_metadata}|{counter}')
            except UnicodeEncodeError:
                with open(_metadata,'w',encoding='latin-1') as tf:
                    tf.write(f'{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]}|IMG|{baseline_metadata}|{counter}')
        else:
            try:
                with open(_metadata,'a',encoding='utf-8') as tf:
                    tf.write(f'\n{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]}|IMG|{baseline_metadata}|{counter}')
            except UnicodeEncodeError:
                with open(_metadata,'a',encoding='latin-1') as tf:
                    tf.write(f'\n{image_path[image_path.rfind("/")+1:image_path.rfind(".")]}_{image_path[image_path.rfind(".")+1:]}|IMG|{baseline_metadata}|{counter}')

        return True


    def searchQuery(self, entry_string : str, check_type : str | tuple[str] | list[str] | set[str] = 'any', size_query : str | None = None, include_entity_name : bool = True, entity_names_only : bool = False, return_tuple : bool = False, max_line_concat : int = 3, save_found_matches : bool = True, save_to_file : bool = False, output_file_type : str = 'excel', output_location : str | None = None, output_name : str | None = None, overwriteOutput : bool = False, csv_field_size_limit : int = 131_072, csv_delimiter : str = ',', overwrite_saved_found_matches : bool = False, terminal_progress_display : bool = False, force_file_generation : bool = True, input_to_continue : bool = False, grace_timer : int = 120) -> tuple[str] | None:
        '''
        This allows, by default, the searching for the presence of specific
        term(s) in entities with data in the database as well as the name of the
        file, or the ability to check for entities of a specific name without
        needing to consider capitalization, the presence of certain random
        alphanumeric characters making things harder to find, and the file
        extension, unless designated.
        '''

        og_check_type = check_type[:]

        getTestName = lambda sub_entry_string : " ".join([segment for segment in tuple(antinoise_list(sub_entry_string)) if segment]).lower()

        if terminal_progress_display and tqdm_imported:
            sys_clear()

        if max_line_concat < 2:
            max_line_concat = 2

        entry_string = entry_string.lower().strip()

        temp_str = tuple(entry_string.split(' '))

        entry_string = " ".join(["".join([segment for segment in tuple(antinoise_list(item)) if segment]) for item in temp_str]).lower()

        del temp_str

        if not len(entry_string):
            if return_tuple:
                return ()
            return None

        while '  ' in entry_string:
            entry_string = entry_string.replace('  ',' ')

        if len(entry_string) < 2:
            if return_tuple:
                return ()
            return None

        valid_size_query_input = False
        if size_query is None:
            size_tester = None
        else:
            if (size_tester := getSizeQueryTuple(size_query)) is None:
                size_tester = None
            else:
                valid_size_query_input = True

        if output_name is None:
            if entry_string[0].isdigit() or not entry_string[0].isalnum():
                output_name = f"searched_term_query_{entry_string}"
            else:
                output_name = entry_string[:]
        elif (output_name := output_name.strip()) == '':
            if entry_string[0].isdigit() or not entry_string[0].isalnum():
                output_name = f"searched_term_query_{entry_string}"
            else:
                output_name = entry_string[:]

        if not len((output_name := fileNameFixer(output_name))):
            output_name = randstr()

        output_file_type = output_file_type.lower().strip()
        output_file_type = output_file_type.replace(' ','')

        testing_entry_string = " ".join([segment for segment in tuple(antinoise_list(entry_string)) if segment]).lower()

        if not output_file_type in {'excel','xlsx','csv','text','txt','log'}:
            output_file_type = 'excel'
        if not exists(f'{self.db_path}/_terms_searched'):
            mkdir(f'{self.db_path}/_terms_searched')
        elif overwrite_saved_found_matches:
            pass
        elif entity_names_only:
            if ' ' in entry_string:
                words = {item : False for item in entry_string.split(' ')}
                test_name_str = set([f"{word}$names" for word in tuple(words.keys())])
                found_name_matches = []
                for previous_search in tuple([txt_file[:txt_file.rfind(".")] for txt_file in tuple(listdir(f'{self.db_path}/_terms_searched'))]):
                    if previous_search in test_name_str:
                        words[previous_search[:previous_search.rfind('$')]] = True
                if len((found_words := tuple([word for word in tuple(words.keys()) if words[word]]))):
                    found_name_matches = set()
                    if isinstance(check_type,str):
                        if (check_type := check_type.lower()) == 'docx':
                            check_type = 'doc'
                        match check_type:
                            case 'all' | 'every' | 'any':
                                for found_word in found_words:
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$names.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if '.' in (file_name := entity[entity.rfind('\\')+1:].lower()):
                                                if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                    found_name_matches.add(entity)
                                            else:
                                                if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name)) if segment]):
                                                    found_name_matches.add(entity)
                            case 'txt' | 'log' | 'bin' | 'pdf' | 'shp' | 'gdb':
                                extension = f'.{check_type}'
                                for found_word in found_words:
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$names.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if '.' in (file_name := entity[entity.rfind('\\')+1:].lower()):
                                                if file_name.endswith(extension):
                                                    if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                        found_name_matches.add(entity)
                            case 'doc':
                                for found_word in found_words:
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$names.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if '.' in (file_name := entity[entity.rfind('\\')+1:].lower()):
                                                if file_name.endswith('.docx'):
                                                    if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                        found_name_matches.add(entity)
                            case 'img':
                                for found_word in found_words:
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$names.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if '.' in (file_name := entity[entity.rfind('\\')+1:].lower()):
                                                if file_name[file_name.rfind('.')+1:] in self.image_types:
                                                    if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                        found_name_matches.add(entity)
                            case 'alia':
                                for found_word in found_words:
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$names.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if '.' in (file_name := entity[entity.rfind('\\')+1:].lower()):
                                                if not file_name[file_name.rfind('.')+1:] in self.valid_extensions:
                                                    if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                        found_name_matches.add(entity)
                                            else:
                                                if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name)) if segment]):
                                                    found_name_matches.add(entity)
                            case _:
                                if self.chloe_vocalization:
                                    playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                                if return_tuple:
                                    return ()
                                return None
                        if len((found_matches := sorted(found_name_matches))):
                            if valid_size_query_input:
                                found_matches = self.simplifyResultsViaSize(found_matches,size_tester,og_check_type,terminal_progress_display)
                            if save_to_file and len((found_matches := tuple(found_matches))):
                                genSearchQueryResultFile(found_matches,output_file_type,output_location,output_name,csv_field_size_limit,csv_delimiter,overwriteOutput,set(self.image_types),force_file_generation,input_to_continue,grace_timer)
                            if return_tuple:
                                if self.chloe_vocalization:
                                    playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                                return found_matches
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return None
                        elif return_tuple:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return ()
                        else:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return None
                    else:
                        check_type = list(check_type)
                        for n in range(len(check_type)):
                            check_type[n] = check_type[n].lower()
                        if 'doc' in check_type:
                            check_type.remove('doc')
                            check_type.append('docx')
                        if 'img' in check_type:
                            check_type.remove('img')
                            for img_type in self.image_types:
                                check_type.append(img_type)
                        check_type = set(check_type)
                        for found_word in found_words:
                            with open(f'{self.db_path}/_terms_searched/{found_word}$names.txt',encoding='utf-8') as tf:
                                while True:
                                    if not (entity := tf.readline()):
                                        break
                                    entity = entity.replace('\\','/').rstrip('\n')
                                    if '.' in (file_name := entity[entity.rfind('/')+1:].lower()):
                                        if file_name[file_name.rfind('.')+1:] in check_type:
                                            if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                found_name_matches.add(entity)
                                    elif 'alia' in check_type:
                                        if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name)) if segment]):
                                            found_name_matches.add(entity)
                        if len((found_matches := sorted(found_name_matches))):
                            if valid_size_query_input:
                                found_matches = self.simplifyResultsViaSize(found_matches,size_tester,og_check_type,terminal_progress_display)
                            if save_to_file and len((found_matches := tuple(found_matches))):
                                genSearchQueryResultFile(found_matches,output_file_type,output_location,output_name,csv_field_size_limit,csv_delimiter,overwriteOutput,set(self.image_types),force_file_generation,input_to_continue,grace_timer)
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            if return_tuple:
                                return found_matches
                            return None
                        elif return_tuple:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return ()
                        else:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return None
            else:
                test_str = f'{entry_string}$names'
                for previous_search in tuple([txt_file[:txt_file.rfind(".")] for txt_file in tuple(listdir(f'{self.db_path}/_terms_searched')) if txt_file.endswith('$names.txt')]):
                    if test_str == previous_search:
                        if isinstance(check_type,str):
                            if (check_type := check_type.lower()) == 'docx':
                                check_type = 'doc'
                            elif check_type in self.image_types:
                                check_type = 'img'
                            match check_type:
                                case 'all' | 'every' | 'any':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if '.' in (file_name := entity[entity.rfind('\\')+1:].lower()):
                                                if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                    found_name_matches.append(entity)
                                            else:
                                                if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name)) if segment]):
                                                    found_name_matches.append(entity)
                                case 'txt' | 'log' | 'bin' | 'pdf' | 'shp' | 'gdb':
                                    extension = f'.{check_type}'
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if entity.lower().endswith(extension):
                                                file_name = entity[entity.rfind('\\')+1:].lower()
                                                if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                    found_name_matches.append(entity)
                                case 'doc':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if entity.lower().endswith('.docx'):
                                                file_name = entity[entity.rfind('\\')+1:].lower()
                                                if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                    found_name_matches.append(entity)
                                case 'img':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if '.' in (file_name := entity[entity.rfind('\\')+1:].lower()):
                                                if file_name[file_name.rfind('.'):] in self.accepted_image_extensions:
                                                    if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                        found_name_matches.append(entity)
                                case 'alia':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if not '.' in (file_name := entity[entity.rfind('\\')+1:].lower()):
                                                if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name)) if segment]):
                                                    found_name_matches.append(entity)
                                            elif not file_name[file_name.rfind('.')+1:] in self.valid_extensions:
                                                if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                    found_name_matches.append(entity)
                                case _:
                                    if self.chloe_vocalization:
                                        playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                                    if return_tuple:
                                        return ()
                                    return None
                            names_found = True
                        elif isinstance(check_type,(set,list,tuple)):
                            check_type = {item.lower() for item in tuple(check_type)}
                            if 'doc' in check_type:
                                check_type.remove('doc')
                                check_type.add('docx')
                            if 'img' in check_type:
                                check_type.remove('img')
                                for extension in self.image_types:
                                    check_type.add(extension)
                            for item in ('all','any','every'):
                                if item in check_type:
                                    check_type.remove(item)
                            if not len(check_type):
                                if self.chloe_vocalization:
                                    playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                                if return_tuple:
                                    return ()
                                return None
                            set_image_types = set(self.image_types)
                            with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                while True:
                                    if not (entity := tf.readline()):
                                        break
                                    entity = entity.rstrip('\n')
                                    if '.' in (file_name := entity[entity.rfind('\\')+1:]):
                                        if (extension := file_name[file_name.rfind('.')+1:].lower()) in check_type:
                                            match extension:
                                                case 'txt' | 'log' | 'bin' | 'pdf' | 'docx' | 'shp' | 'gdb':
                                                    if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                        found_name_matches.append(entity)
                                                case _:
                                                    if extension in set_image_types:
                                                        if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                            found_name_matches.append(entity)
                                                    elif 'alia' in check_type:
                                                        if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                            found_name_matches.append(entity)
                                    elif 'alia' in check_type:
                                        if testing_entry_string in " ".join([segment for segment in tuple(antinoise_list(file_name)) if segment]):
                                            found_name_matches.append(entity)
                        elif return_tuple:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return ()
                        else:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return None
                        if len((found_matches := tuple(found_name_matches))):
                            if valid_size_query_input:
                                found_matches = self.simplifyResultsViaSize(found_matches,size_tester,og_check_type,terminal_progress_display)
                            if save_to_file and len((found_matches := tuple(found_matches))):
                                genSearchQueryResultFile(found_matches,output_file_type,output_location,output_name,csv_field_size_limit,csv_delimiter,overwriteOutput,set(self.image_types),force_file_generation,input_to_continue,grace_timer)
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            if return_tuple:
                                return found_matches
                            return None
                        elif return_tuple:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return ()
                        else:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return None
        else:
            if ' ' in entry_string:
                words = {item : [False,False,False] for item in entry_string.split(' ')}
                test_contents_str = set([f"{word}$contents" for word in tuple(words.keys())])
                test_name_str = set([f"{word}$names" for word in tuple(words.keys())])
                found_matches = [] ; found_name_matches = []
                for previous_search in tuple([txt_file[:txt_file.rfind(".")] for txt_file in tuple(listdir(f'{self.db_path}/_terms_searched'))]):
                    if previous_search.endswith('$contents'):
                        if previous_search in test_contents_str:
                            words[previous_search[:previous_search.rfind('$')]][0] = True
                            words[previous_search[:previous_search.rfind('$')]][1] = True
                    elif previous_search in test_name_str:
                        words[previous_search[:previous_search.rfind('$')]][0] = True
                        words[previous_search[:previous_search.rfind('$')]][2] = True
                if len((found_words := tuple([word for word in tuple(words.keys()) if words[word][0]]))):
                    found_name_matches = set()
                    if isinstance(check_type,str):
                        if (check_type := check_type.lower()) == 'docx':
                            check_type = 'doc'
                        elif check_type in self.image_types:
                            check_type = 'img'
                        anything = {'any','all','every'}
                        line_count_contents = {found_word : 0 for found_word in found_words}
                        if include_entity_name:
                            for found_word in found_words:
                                if words[found_word][1]:
                                    counter = 0
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$contents.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            counter += 1
                                    line_count_contents[found_word] = counter
                                if words[found_word][2]:
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$names.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip("\n")
                                            file_name = entity[entity.rfind('\\')+1:].lower()
                                            if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                found_name_matches.add(entity)

                        else:
                            for found_word in found_words:
                                if words[found_word][1]:
                                    counter = 0
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$contents.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            counter += 1
                                    line_count_contents[found_word] = counter
                        found_name_matches = list(found_name_matches) ; least_items = "NOTHING" ; min_num = 10_000_000_000
                        for found_word in found_words:
                            if min_num > line_count_contents[found_word]:
                                least_items = found_word[:]
                                min_num = line_count_contents[found_word]
                        relevant_entities = []
                        with open(f'{self.db_path}/_terms_searched/{found_word}$contents.txt',encoding='utf-8') as tf:
                            while True:
                                if not (entity := tf.readline()):
                                    break
                                relevant_entities.append(entity.rstrip('\n'))
                        grouped_entities = {}
                        for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                            if (zip_name := self.crintum_pointer[relevant_entity[:relevant_entity.rfind("\\")].replace('\\','/')]) in grouped_entities.keys():
                                grouped_entities[zip_name].add(relevant_entity[relevant_entity.rfind('\\')+1:])
                            else:
                                grouped_entities[zip_name] = {relevant_entity[relevant_entity.rfind("\\")+1:]}
                        if tqdm_imported:
                            iterator = tqdm(tuple(grouped_entities.keys()),disable = not terminal_progress_display, desc = f"Searching for instances of {entry_string}")
                        else:
                            iterator = tuple(grouped_entities.keys())
                        if not check_type in anything:
                            for used_name in iterator:
                                current_grouping = grouped_entities[used_name]
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := zf.namelist()) and check_type != 'gdb':
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                line = tuple(decodeZipTxtLine(line).split('|'))
                                                if "%s.%s" % (line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]) in current_grouping:
                                                    if line[1].lower() == check_type:
                                                        match line[1]:
                                                            case 'TXT':
                                                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'_txt_files/{line[0]}.txt').readlines()),max_line_concat):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                            case 'LOG':
                                                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'_log_files/{line[0]}.log').readlines()),max_line_concat):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                            case 'BIN':
                                                                if isQueryMatchHod(entry_string,tuple(zf.open(f'{line[0]}/bin_extracted_text.txt').readlines())):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                            case 'PDF':
                                                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/pdf_metadata.txt').readlines()),max_line_concat):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                                    continue
                                                                if line[-2] != '0':
                                                                    if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/pdf_extracted_text.txt').readlines()),max_line_concat):
                                                                        found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                            case 'DOC':
                                                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/doc_metadata.txt').readlines()),max_line_concat):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                                    continue
                                                                if line[-2] != '0':
                                                                    if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/doc_extracted_text.txt').readlines()),max_line_concat):
                                                                        found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                            case 'SHP':
                                                                if isQueryMatchChochmah(entry_string,f'_shp_files/{line[0]}.txt',zf):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                            case _:
                                                                pass
                                    elif check_type == 'gdb':
                                        for item in tuple(items):
                                            if not '_gdb/' in item.lower():
                                                items.remove(item)
                                        gdb_items = {}
                                        for item in (items := tuple(items)):
                                            if (gdb_entity := item[:item.find('/')]) in gdb_items.keys():
                                                gdb_items[gdb_entity].append(item[item.find('/')+1:])
                                            else:
                                                gdb_items[gdb_entity] = [item[item.find('/')+1:]]
                                        for gdb_item in tuple(gdb_items.keys()):
                                            if not "%s.%s" % (gdb_item[:gdb_item.rfind('_')],gdb_item[gdb_item.rfind('_')+1:]) in current_grouping:
                                                del gdb_items[gdb_item]
                                        for gdb_item in tuple(gdb_items.keys()):
                                            for item in tuple(gdb_items[gdb_item]):
                                                if isQueryMatchChochmah(entry_string,f"{gdb_item}/{item}",zf):
                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),gdb_item[:gdb_item.rfind('_')],gdb_item[gdb_item.rfind('_')+1:]))
                                                    break
                        else:
                            for used_name in iterator:
                                current_grouping = grouped_entities[used_name]
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := set(zf.namelist())):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                line = tuple(decodeZipTxtLine(line).split('|'))
                                                if "%s.%s" % (line[0][:line[0].rfind("_")],line[0][line[0].rfind("_")+1:]) in grouped_entities[used_name]:
                                                    match line[1]:
                                                        case 'TXT':
                                                            if isQueryMatchGewurah(entry_string,tuple(zf.open(f'_txt_files/{line[0]}.txt').readlines()),max_line_concat):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'LOG':
                                                            if isQueryMatchGewurah(entry_string,tuple(zf.open(f'_log_files/{line[0]}.log').readlines()),max_line_concat):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'BIN':
                                                            if isQueryMatchHod(entry_string,tuple(zf.open(f'{line[0]}/bin_extracted_text.txt').readlines())):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'PDF':
                                                            if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/pdf_metadata.txt').readlines()),max_line_concat):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                                continue
                                                            if line[-2] != '0':
                                                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/pdf_extracted_text.txt').readlines()),max_line_concat):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'DOC':
                                                            if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/doc_metadata.txt').readlines()),max_line_concat):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                                continue
                                                            if line[-2] != '0':
                                                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/doc_extracted_text.txt').readlines()),max_line_concat):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'SHP':
                                                            if isQueryMatchChochmah(entry_string,f'_shp_files/{line[0]}.txt',zf):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case _:
                                                            pass
                                        items.remove('_metadata.txt')
                                    for item in tuple(items):
                                        if not '_gdb/' in item.lower():
                                            items.remove(item)
                                    gdb_items = {}
                                    for item in (items := tuple(items)):
                                        if (gdb_entity := item[:item.find('/')]) in gdb_items.keys():
                                            gdb_items[gdb_entity].append(item[item.find('/')+1:])
                                        else:
                                            gdb_items[gdb_entity] = [item[item.find('/')+1:]]
                                    for gdb_item in tuple(gdb_items.keys()):
                                        if not "%s.%s" % (gdb_item[:gdb_item.rfind('_')],gdb_item[gdb_item.rfind('_')+1:]) in current_grouping:
                                            del gdb_items[gdb_item]
                                    for gdb_item in tuple(gdb_items.keys()):
                                        for item in tuple(gdb_items[gdb_item]):
                                            if isQueryMatchChochmah(entry_string,f"{gdb_item}/{item}",zf):
                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),gdb_item[:gdb_item.rfind('_')],gdb_item[gdb_item.rfind('_')+1:]))
                                                break
                    elif isinstance(check_type,(tuple,list,set)):
                        check_type = {item.strip().lower() for item in check_type}
                        if 'docx' in check_type:
                            check_type.remove('docx')
                            check_type.add('doc')
                        for item in self.image_types:
                            if item in check_type:
                                check_type.add('img')
                                check_type.remove(item)
                        for item in ('any','all','every'):
                            if item in check_type:
                                check_type.remove(item)
                        if not len(check_type):
                            if return_tuple:
                                return ()
                            return None
                        line_count_contents = {found_word : 0 for found_word in found_words}
                        if include_entity_name:
                            for found_word in found_words:
                                if words[found_word][1]:
                                    counter = 0
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$contents.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            counter += 1
                                    line_count_contents[found_word] = counter
                                if words[found_word][2]:
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$names.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip("\n")
                                            file_name = entity[entity.rfind('\\')+1:].lower()
                                            if testing_entry_string in ' '.join([segment for segment in tuple(antinoise_list(file_name[:file_name.rfind('.')])) if segment]):
                                                found_name_matches.add(entity)
                        else:
                            for found_word in found_words:
                                if words[found_word][1]:
                                    counter = 0
                                    with open(f'{self.db_path}/_terms_searched/{found_word}$contents.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            counter += 1
                                    line_count_contents[found_word] = counter
                        found_name_matches = list(found_name_matches) ; least_items = "NOTHING" ; min_num = 10_000_000_000
                        for found_word in found_words:
                            if min_num > line_count_contents[found_word]:
                                least_items = found_word[:]
                                min_num = line_count_contents[found_word]
                        relevant_entities = []
                        with open(f'{self.db_path}/_terms_searched/{found_word}$contents.txt',encoding='utf-8') as tf:
                            while True:
                                if not (entity := tf.readline()):
                                    break
                                relevant_entities.append(entity.rstrip('\n'))
                        grouped_entities = {}
                        for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                            if (zip_name := self.crintum_pointer[relevant_entity[:relevant_entity.rfind("\\")].replace('\\','/')]) in grouped_entities.keys():
                                grouped_entities[zip_name].add(relevant_entity[relevant_entity.rfind('\\')+1:])
                            else:
                                grouped_entities[zip_name] = {relevant_entity[relevant_entity.rfind("\\")+1:]}
                        if tqdm_imported:
                            iterator = tqdm(tuple(grouped_entities.keys()),disable = not terminal_progress_display, desc = f"Searching for instances of {entry_string}")
                        else:
                            iterator = tuple(grouped_entities.keys())
                        for used_name in iterator:
                            current_grouping = grouped_entities[used_name]
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_metadata.txt' in (items := zf.namelist()):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = tuple(decodeZipTxtLine(line).split('|'))
                                            if line[1].lower() in check_type:
                                                if "%s.%s" % (line[0][:line[0].rfind("_")],line[0][line[0].rfind("_")+1:]) in current_grouping:
                                                    match line[1]:
                                                        case 'TXT':
                                                            if isQueryMatchGewurah(entry_string,tuple(zf.open(f'_txt_files/{line[0]}.txt').readlines()),max_line_concat):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'LOG':
                                                            if isQueryMatchGewurah(entry_string,tuple(zf.open(f'_log_files/{line[0]}.log').readlines()),max_line_concat):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'BIN':
                                                            if isQueryMatchHod(entry_string,tuple(zf.open(f'{line[0]}/bin_extracted_text.txt').readlines())):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'PDF':
                                                            if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/pdf_metadata.txt').readlines()),max_line_concat):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                                continue
                                                            if line[-2] != '0':
                                                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/pdf_extracted_text.txt').readlines()),max_line_concat):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'DOC':
                                                            if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/doc_metadata.txt').readlines()),max_line_concat):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                                continue
                                                            if line[-2] != '0':
                                                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{line[0]}/doc_extracted_text.txt').readlines()),max_line_concat):
                                                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case 'SHP':
                                                            if isQueryMatchChochmah(entry_string,f'_shp_files/{line[0]}.txt',zf):
                                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                                                        case _:
                                                            pass
                                    items.remove('_metadata.txt')
                                if 'gdb' in check_type:
                                    for item in tuple(items):
                                        if not '_gdb/' in item.lower():
                                            items.remove(item)
                                    gdb_items = {}
                                    for item in (items := tuple(items)):
                                        if (gdb_entity := item[:item.find('/')]) in gdb_items.keys():
                                            gdb_items[gdb_entity].append(item[item.find('/')+1:])
                                        else:
                                            gdb_items[gdb_entity] = [item[item.find('/')+1:]]
                                    for gdb_item in tuple(gdb_items.keys()):
                                        if not "%s.%s" % (gdb_item[:gdb_item.rfind('_')],gdb_item[gdb_item.rfind('_')+1:]) in current_grouping:
                                            del gdb_items[gdb_item]
                                    for gdb_item in tuple(gdb_items.keys()):
                                        for item in tuple(gdb_items[gdb_item]):
                                            if isQueryMatchChochmah(entry_string,f"{gdb_item}/{item}",zf):
                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),gdb_item[:gdb_item.rfind('_')],gdb_item[gdb_item.rfind('_')+1:]))
                                                break
                    elif return_tuple:
                        return ()
                    else:
                        return None
                    if len((found_matches := sorted(set(found_matches + found_name_matches)))):
                        if valid_size_query_input:
                            found_matches = self.simplifyResultsViaSize(found_matches,size_tester,og_check_type,terminal_progress_display)
                        if save_to_file and len((found_matches := tuple(found_matches))):
                            genSearchQueryResultFile(found_matches,output_file_type,output_location,output_name,csv_field_size_limit,csv_delimiter,overwriteOutput,set(self.image_types),force_file_generation,input_to_continue,grace_timer)
                        if self.chloe_vocalization:
                            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                        if return_tuple:
                            return found_matches
                        return None
                    elif return_tuple:
                        if self.chloe_vocalization:
                            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                        return ()
                    else:
                        if self.chloe_vocalization:
                            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                        return None
            else:
                # Ensure that relevant data actually exists.
                contents_found = False ; names_found = False
                test_contents_str = f'{entry_string}$contents' ; test_name_str = f'{entry_string}$names'
                found_matches = [] ; found_name_matches = []
                for previous_search in tuple([txt_file[:txt_file.rfind(".")] for txt_file in tuple(listdir(f'{self.db_path}/_terms_searched'))]):
                    if test_contents_str == previous_search:
                        contents_found = True
                        if isinstance(check_type,str):
                            if (check_type := check_type.lower()) == 'docx':
                                check_type = 'doc'
                            match check_type:
                                case 'all' | 'every' | 'any':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            found_matches.append(entity.rstrip('\n'))
                                case 'txt' | 'log' | 'bin' | 'pdf' | 'shp' | 'gdb':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if entity.lower().endswith(f'.{check_type}'):
                                                found_matches.append(entity)
                                case 'doc':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if entity.lower().endswith('.docx'):
                                                found_matches.append(entity)
                                case 'img':
                                    temp_extensions = tuple(self.accepted_image_extensions)
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            for extension in temp_extensions:
                                                if entity.lower().endswith(extension):
                                                    found_matches.append(entity)
                                                    break
                                case 'alia':
                                    temp_extensions = tuple(list(self.image_types) + ['txt','bin','pdf','docx','shp','gdb'])
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            for extension in temp_extensions:
                                                if not entity.lower()[entity.rfind(".")+1:].endswith(extension) or not '.' in entity:
                                                    found_matches.append(entity)
                                                    break
                                case _:
                                    if return_tuple:
                                        return ()
                                    return None
                            contents_found = True
                        elif isinstance(check_type,(tuple,set,list)):
                            check_type = {item.lower() for item in tuple(check_type)}
                            if 'docx' in check_type:
                                check_type.remove('docx')
                                check_type.add('doc')
                            if 'img' in check_type:
                                check_type.remove('img')
                                for extension in self.image_types:
                                    check_type.add(extension)
                            for item in ('all','any','every'):
                                if item in check_type:
                                    check_type.remove(item)
                            if not len(check_type):
                                if self.chloe_vocalization:
                                    playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                                if return_tuple:
                                    return ()
                                return None
                            irrelevant_extensions = set(['txt','bin','log','gdb','pdf','docx','shp'] + list((image_types_set := set(self.image_types))))
                            with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                while True:
                                    if not (entity := tf.readline()):
                                        break
                                    entity = entity.rstrip('\n')
                                    if (extension := entity[entity.rfind('.')+1:].lower()) in check_type:
                                        match extension:
                                            case 'txt' | 'log' | 'bin' | 'pdf' | 'doc' | 'shp' | 'gdb':
                                                found_matches.append(entity)
                                            case _:
                                                if extension in image_types_set:
                                                    found_matches.append(entity)
                                                elif not extension in irrelevant_extensions and "alia" in check_type:
                                                    found_matches.append(entity)
                        elif return_tuple:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return ()
                        else:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return None
                    elif test_name_str == previous_search:
                        names_found = True
                        if isinstance(check_type,str):
                            if (check_type := check_type.lower()) == 'docx':
                                check_type = 'doc'
                            match check_type:
                                case 'all' | 'every' | 'any':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            found_name_matches.append(entity.rstrip('\n'))
                                case 'txt' | 'log' | 'bin' | 'pdf' | 'shp' | 'gdb':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if entity.lower().endswith(f'.{check_type}'):
                                                found_name_matches.append(entity)
                                case 'doc':
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            if entity.lower().endswith('.docx'):
                                                found_name_matches.append(entity)
                                case 'img':
                                    temp_extensions = tuple(self.accepted_image_extensions)
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            for extension in temp_extensions:
                                                if entity.lower().endswith(extension):
                                                    found_name_matches.append(entity)
                                                    break
                                case 'alia':
                                    temp_extensions = tuple(list(self.image_types) + ['txt','log','bin','pdf','docx','shp','gdb'])
                                    with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = entity.rstrip('\n')
                                            for extension in temp_extensions:
                                                if not entity.lower()[entity.rfind(".")+1:].endswith(extension):
                                                    found_name_matches.append(entity)
                                                    break
                                case _:
                                    if return_tuple:
                                        return ()
                                    return None
                            names_found = True
                        elif isinstance(check_type,(set,list,tuple)):
                            check_type = {item.lower() for item in tuple(check_type)}
                            if 'docx' in check_type:
                                check_type.remove('docx')
                                check_type.add('doc')
                            if 'img' in check_type:
                                check_type.remove('img')
                                for extension in self.image_types:
                                    check_type.add(extension)
                            for item in ('all','any','every'):
                                if item in check_type:
                                    check_type.remove(item)
                            if not len(check_type):
                                if self.chloe_vocalization:
                                    playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                                if return_tuple:
                                    return ()
                                return None
                            irrelevant_extensions = set(['txt','log','bin','gdb','pdf','docx','shp'] + list((image_types_set := set(self.image_types))))
                            with open(f'{self.db_path}/_terms_searched/{previous_search}.txt',encoding='utf-8') as tf:
                                while True:
                                    if not (entity := tf.readline()):
                                        break
                                    entity = entity.rstrip('\n')
                                    if (extension := entity[entity.rfind('.')+1:].lower()) in check_type:
                                        match extension:
                                            case 'txt' | 'log' | 'bin' | 'pdf' | 'doc' | 'shp' | 'gdb':
                                                found_name_matches.append(entity)
                                            case _:
                                                if extension in image_types_set:
                                                    found_name_matches.append(entity)
                                                elif not extension in irrelevant_extensions and "alia" in check_type:
                                                    found_name_matches.append(entity)
                        elif return_tuple:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return ()
                        else:
                            if self.chloe_vocalization:
                                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                            return None
                    if any((contents_found,names_found)):
                        if include_entity_name:
                            found_matches = set(list(found_matches)+list(found_name_matches))
                        else:
                            found_matches = set(found_matches)
                        if valid_size_query_input:
                            found_matches = self.simplifyResultsViaSize(found_matches,size_tester,og_check_type,terminal_progress_display)
                        if save_to_file and len((found_matches := tuple(found_matches))):
                            genSearchQueryResultFile(found_matches,output_file_type,output_location,output_name,csv_field_size_limit,csv_delimiter,overwriteOutput,set(self.image_types),force_file_generation,input_to_continue,grace_timer)
                        if self.chloe_vocalization:
                            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                        if return_tuple:
                            return found_matches
                        return None

        found_matches = [] ; found_name_matches = []
        if tqdm_imported:
            iterator = tqdm(tuple(self.used_names), disable = not terminal_progress_display, desc = f"Searching for instances of {entry_string}")
        else:
            iterator = tuple(self.used_names)
        if not ' ' in entry_string:
            for used_name in iterator:
                extracted_data = {}
                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                    for item in (items := tuple(zf.namelist())):
                        if '/' in item[:-1]:
                            if not (folder_name := item[:item.find("/")]) in extracted_data.keys():
                                extracted_data[folder_name] = [item[item.find("/")+1:]]
                            else:
                                extracted_data[folder_name].append(item[item.find("/")+1:])
                    if '_alia_dosieroj.txt' in items:
                        with zf.open('_alia_dosieroj.txt') as tf:
                            while True:
                                if not (entity := tf.readline()):
                                    break
                                if entry_string in getTestName((entity := decodeZipTxtLine(entity).split('|')[0])):
                                    found_name_matches.append("%s\\%s" % (self.path_pointer[used_name].replace('/','\\'),entity))
                    for classify in tuple(extracted_data.keys()):
                        if classify == '_txt_files':
                            for txt_file in extracted_data[classify]:
                                if testing_entry_string in getTestName(txt_file):
                                    found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if isQueryMatchKether(entry_string,tuple(zf.open(f'_txt_files/{txt_file}').readlines())):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                        if classify == '_log_files':
                            for txt_file in extracted_data[classify]:
                                if testing_entry_string in getTestName(txt_file):
                                    found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if isQueryMatchKether(entry_string,tuple(zf.open(f'_log_files/{txt_file}').readlines())):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                        elif classify.lower().endswith('_bin'):
                            if testing_entry_string in getTestName(classify):
                                found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                            if 'bin_extracted_text.txt' in extracted_data[classify]:
                                if (txt_file := f'{file_name}/bin_extracted_text.txt') in items:
                                    if not isQueryMatchHessed(entry_string,tuple(zf.open(txt_file).readlines())):
                                        found_matches.remove("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),classify[:-4],classify[-3:]))
                                else:
                                    found_matches.remove("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),classify[:-4],classify[-3:]))
                        elif classify == '_shp_files':
                            for txt_file in extracted_data[classify]:
                                if testing_entry_string in getTestName(txt_file):
                                    found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if isQueryMatchDaath(entry_string,f'_shp_files/{txt_file}',zf):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                        elif classify.lower().endswith('_gdb'):
                            if testing_entry_string in getTestName(classify):
                                found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                            for txt_file in extracted_data[classify]:
                                if isQueryMatchDaath(entry_string,f'{classify}/{txt_file}',zf):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                                    break
                        elif classify.lower().endswith('_pdf'):
                            if testing_entry_string in getTestName(classify):
                                found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                            if 'image_histogram_data.txt' in extracted_data[classify]:
                                extracted_data[classify].remove('image_histogram_data.txt')
                            for txt_file in extracted_data[classify]:
                                if isQueryMatchYesod(entry_string,tuple(zf.open(f'{classify}/{txt_file}').readlines())):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                                    break
                        elif classify.lower().endswith('_docx'):
                            if testing_entry_string in getTestName(classify):
                                found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-5],classify[-4:]))
                            if 'image_histogram_data.txt' in extracted_data[classify]:
                                extracted_data[classify].remove('image_histogram_data.txt')
                            for txt_file in extracted_data[classify]:
                                if isQueryMatchYesod(entry_string,tuple(zf.open(f'{classify}/{txt_file}').readlines())):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-5],classify[-4:]))
                                    break
                        elif classify == '_images':
                            for txt_file in extracted_data[classify]:
                                txt_file = txt_file[:txt_file.rfind('.')]
                                if entry_string in getTestName(txt_file):
                                    found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:txt_file.rfind('_')],txt_file[txt_file.rfind('_')+1:]))
            if save_found_matches:
                if len((found_matches := tuple(sorted(found_matches)))):
                    with open(f'{self.db_path}/_terms_searched/{entry_string}$contents.txt','w',encoding='utf-8') as tf:
                        tf.write(found_matches[0])
                        for n in range(1,len(found_matches)):
                            tf.write(f'\n{found_matches[n]}')
                else:
                    with open(f'{self.db_path}/_terms_searched/{entry_string}$contents.txt','w',encoding='utf-8') as tf:
                        pass
                if len((found_name_matches := tuple(sorted(found_name_matches)))):
                    with open(f'{self.db_path}/_terms_searched/{entry_string}$names.txt','w',encoding='utf-8') as tf:
                        tf.write(found_name_matches[0])
                        for n in range(1,len(found_name_matches)):
                            tf.write(f'\n{found_name_matches[n]}')
                else:
                    with open(f'{self.db_path}/_terms_searched/{entry_string}$names.txt','w',encoding='utf-8') as tf:
                        pass
        else:
            terms = tuple(entry_string.split(' '))
            if save_found_matches:
                term_memories = {term : [] for term in terms} ; term_name_memories = {term : [] for term in terms}
            for used_name in iterator:
                extracted_data = {}
                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                    for item in (items := tuple(zf.namelist())):
                        if '/' in item[:-1]:
                            if not (folder_name := item[:item.find("/")]) in extracted_data.keys(): extracted_data[folder_name] = [item[item.find("/")+1:]]
                            else: extracted_data[folder_name].append(item[item.find("/")+1:])
                    if '_alia_dosieroj.txt' in items:
                        with zf.open(f'_alia_dosieroj.txt') as tf:
                            while True:
                                if not (entity := tf.readline()):
                                    break
                                entity = decodeZipTxtLine(entity).split('|')[0]
                                if testing_entry_string in (test_name := getTestName(entity)):
                                    found_name_matches.append("%s\\%s" % (self.path_pointer[used_name].replace('/','\\'),entity))
                                for term in terms:
                                    if term in test_name:
                                        term_name_memories[term].append("%s\\%s" % (self.path_pointer[used_name].replace('/','\\'),entity))
                    for classify in tuple(extracted_data.keys()):
                        if classify == '_txt_files':
                            for txt_file in extracted_data[classify]:
                                if testing_entry_string in getTestName(txt_file):
                                    found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if isQueryMatchGewurah(entry_string,(txt_lines := tuple(zf.open(f'_txt_files/{txt_file}').readlines())),max_line_concat):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if save_found_matches:
                                    for term in terms:
                                        if term.replace('_',' ') in getTestName(txt_file):
                                            term_name_memories[term].append("%s\\%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file))
                                        if isQueryMatchKether(term,txt_lines):
                                            term_memories[term].append("%s\\%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file))
                        elif classify == '_log_files':
                            for txt_file in extracted_data[classify]:
                                if testing_entry_string in getTestName(txt_file):
                                    found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if isQueryMatchGewurah(entry_string,(txt_lines := tuple(zf.open(f'_log_files/{txt_file}').readlines())),max_line_concat):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if save_found_matches:
                                    for term in terms:
                                        if term.replace('_',' ') in getTestName(txt_file):
                                            term_name_memories[term].append("%s\\%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file))
                                        if isQueryMatchKether(term,txt_lines):
                                            term_memories[term].append("%s\\%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file))
                        elif classify.lower().endswith('_bin'):
                            if testing_entry_string in getTestName(classify):
                                found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),classify[:-4],classify[-3:]))
                            if 'bin_extracted_text.txt' in extracted_data[classify]:
                                if isQueryMatchHod(entry_string,(txt_lines := tuple(zf.open(f'{classify}/bin_extracted_text.txt').readlines()))):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                                if save_found_matches:
                                    for term in terms:
                                        if term.replace('_',' ') in getTestName(txt_file):
                                            term_name_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                                        if isQueryMatchHessed(term,txt_lines):
                                            term_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                        elif classify == '_shp_files':
                            for txt_file in extracted_data[classify]:
                                if testing_entry_string in getTestName(txt_file):
                                    found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if isQueryMatchChochmah(entry_string,f'_shp_files/{txt_file}',zf):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                if save_found_matches:
                                    for term in terms:
                                        if term.replace('_',' ') in getTestName(txt_file):
                                            term_name_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                                        if isQueryMatchDaath(term,f'_shp_files/{txt_file}',zf):
                                            term_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:-8],txt_file[txt_file.rfind('_')+1:txt_file.rfind('.')]))
                        elif classify.lower().endswith('_gdb'):
                            if testing_entry_string in getTestName(classify):
                                found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                            for txt_file in extracted_data[classify]:
                                if isQueryMatchChochmah(entry_string,f'{classify}/{txt_file}',zf):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                                    break
                            if save_found_matches:
                                for term in terms:
                                    for txt_file in extracted_data[classify]:
                                        if term.replace('_',' ') in getTestName(txt_file):
                                            term_name_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                                        if isQueryMatchDaath(term,f'{classify}/{txt_file}',zf):
                                            term_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                        elif classify.lower().endswith('_pdf'):
                            if testing_entry_string in getTestName(classify):
                                found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                            if 'image_histogram_data.txt' in extracted_data[classify]:
                                extracted_data[classify].remove('image_histogram_data.txt')
                            for txt_file in extracted_data[classify]:
                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{classify}/{txt_file}').readlines()),max_line_concat):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                                    break
                            if save_found_matches:
                                for term in terms:
                                    for txt_file in extracted_data[classify]:
                                        if term.replace('_',' ') in getTestName(txt_file):
                                            term_name_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                                        if isQueryMatchYesod(term,tuple(zf.open(f'{classify}/{txt_file}').readlines())):
                                            term_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-4],classify[-3:]))
                        elif classify.lower().endswith('_docx'):
                            if testing_entry_string in getTestName(classify):
                                found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-5],classify[-4:]))
                            if 'image_histogram_data.txt' in extracted_data[classify]:
                                extracted_data[classify].remove('image_histogram_data.txt')
                            for txt_file in extracted_data[classify]:
                                if isQueryMatchGewurah(entry_string,tuple(zf.open(f'{classify}/{txt_file}').readlines()),max_line_concat):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-5],classify[-4:]))
                                    break
                            if save_found_matches:
                                for term in terms:
                                    for txt_file in extracted_data[classify]:
                                        if term.replace('_',' ') in getTestName(txt_file):
                                            term_name_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-5],classify[-4:]))
                                        if isQueryMatchYesod(term,tuple(zf.open(f'{classify}/{txt_file}').readlines())):
                                            term_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),classify[:-5],classify[-4:]))
                        elif classify == '_images':
                            for txt_file in extracted_data[classify]:
                                txt_file = txt_file[:txt_file.rfind('.')]
                                if testing_entry_string in (test_name := getTestName(txt_file)):
                                    found_name_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:txt_file.rfind("_")],txt_file[txt_file.rfind("_")+1:]))
                                if save_found_matches:
                                    for term in terms:
                                        if term.replace('_',' ') in test_name:
                                            term_name_memories[term].append("%s\\%s.%s" % (self.path_pointer[used_name].replace("/","\\"),txt_file[:txt_file.rfind("_")],txt_file[txt_file.rfind("_")+1:]))
            if save_found_matches:
                for term in terms:
                    if not len(term_memories[term]):
                        del term_memories[term]
                        with open(f'{self.db_path}/_terms_searched/{term}$contents.txt','w',encoding='utf-8') as tf:
                            pass
                    else:
                        term_memories[term] = tuple(sorted(term_memories[term]))
                        with open(f'{self.db_path}/_terms_searched/{term}$contents.txt','w',encoding='utf-8') as tf:
                            tf.write(term_memories[term][0])
                            for n in range(1,len(term_memories[term])):
                                tf.write(f'\n{term_memories[term][n]}')
                    if not len(term_name_memories[term]):
                        del term_name_memories[term]
                        with open(f'{self.db_path}/_terms_searched/{term}$names.txt','w',encoding='utf-8') as tf:
                            pass
                    else:
                        term_name_memories[term] = tuple(sorted(term_name_memories[term]))
                        with open(f'{self.db_path}/_terms_searched/{term}$names.txt','w',encoding='utf-8') as tf:
                            tf.write(term_name_memories[term][0])
                            for n in range(1,len(term_name_memories[term])):
                                tf.write(f'\n{term_name_memories[term][n]}')

        try: del extracted_data
        except NameError: pass
        try: del extracted_data_keys
        except NameError: pass
        try: del txt_lines
        except NameError: pass
        try: del items
        except NameError: pass
        try: del txt_lines
        except NameError: pass
        try: del folder_name
        except NameError: pass

        if isinstance(check_type,str):
            check_type = check_type.lower()
            match check_type:
                case 'all' | 'any' | 'every':
                    pass
                case 'txt' | 'log' | 'bin' | 'pdf' | 'gdb' | 'shp':
                    if entity_names_only:
                        found_matches = sorted([found_name_match for found_name_match in found_name_matches if found_name_match.lower().endswith('.txt')])
                    else:
                        found_matches = sorted(set([found_match for found_match in found_matches if found_match.lower().endswith('.txt')] + [found_name_match for found_name_match in found_name_matches if found_name_match.lower().endswith('.txt')]))
                case 'doc':
                    if entity_names_only:
                        found_matches = sorted([found_name_match for found_name_match in found_name_matches if found_name_match.lower().endswith('.docx')])
                    else:
                        found_matches = sorted(set([found_match for found_match in found_matches if found_match.lower().endswith('.docx')] + [found_name_match for found_name_match in found_name_matches if found_name_match.lower().endswith('.docx')]))
                case 'img':
                    if not include_entity_name:
                        if return_tuple:
                            return ()
                        return None
                    check_type = set(self.image_types)
                    found_matches = sorted([found_name_match for found_name_match in found_name_matches if found_name_match.lower()[found_name_match.rfind('.'):] in check_type])
                case _:
                    if not include_entity_name:
                        if return_tuple:
                            return ()
                        return None
                    irrelevant_extensions = set(['txt','log','bin','gdb','pdf','docx','shp'] + list((self.image_types)))
                    found_matches = sorted([found_name_match for found_name_match in found_name_matches if found_name_match.lower()[found_name_match.rfind(".")+1:]])
            if not len(found_matches):
                if return_tuple:
                    return ()
                return None
        elif isinstance(check_type,(tuple,list,set)):
            check_type = {item.lower().replace(' ','') for item in tuple(check_type)}
            if 'img' in check_type:
                for img_type in self.image_types:
                    check_type.add(img_type)
                check_type.remove('img')
            if 'doc' in check_type:
                check_type.remove('doc')
                check_type.add('docx')
            for item in ('all','any','every'):
                if item in check_type:
                    check_type.remove(item)
            if not len(check_type):
                if self.chloe_vocalization:
                    playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                if return_tuple:
                    return ()
                return None
            if entity_names_only:
                if 'alia' in check_type:
                    check_type.remove('alia')
                    irrelevant_extensions = set(['txt','log','bin','gdb','pdf','docx','shp'] + list((self.image_types)))
                    alia_check_extensions = {irrelevant_extension for irrelevant_extension in tuple(irrelevant_extensions) if not irrelevant_extension in check_type}
                    found_matches = []
                    for found_name_match in found_name_matches:
                        if (extension := found_name_match[found_name_match.rfind('.')+1:]) in check_type or extension in alia_check_extensions:
                            found_matches.append(found_name_match)
                else:
                    found_matches = sorted([found_name_match for found_name_match in found_name_matches if found_name_match.lower()[found_name_match.rfind('.')+1:] in check_type])
            elif include_entity_name:
                if 'alia' in check_type:
                    check_type.remove('alia')
                    irrelevant_extensions = set(['txt','log','bin','gdb','pdf','docx','shp'] + list((self.image_types)))
                    alia_check_extensions = {irrelevant_extension for irrelevant_extension in tuple(irrelevant_extensions) if not irrelevant_extension in check_type}
                    neo_found_matches = []
                    for found_match in tuple(set(list(found_name_matches)+list(found_matches))):
                        if (extension := found_match[found_match.rfind('.')+1:]) in check_type or extension in alia_check_extensions:
                            neo_found_matches.append(found_match)
                    found_matches = sorted(neo_found_matches)
                    del neo_found_matches
                else:
                    found_matches = sorted(set([found_name_match for found_name_match in found_name_matches if found_name_match.lower()[found_name_match.rfind('.')+1:] in check_type] + [found_match for found_match in found_matches if found_match.lower()[found_match.rfind('.')+1:] in check_type]))
            else:
                if 'alia' in check_type:
                    check_type.remove('alia')
                    irrelevant_extensions = set(['txt','log','bin','gdb','pdf','docx','shp'] + list((self.image_types)))
                    alia_check_extensions = {irrelevant_extension for irrelevant_extension in tuple(irrelevant_extensions) if not irrelevant_extension in check_type}
                    neo_found_matches = []
                    for found_match in found_matches:
                        if (extension := found_match[found_match.rfind('.')+1:]) in check_type or extension in alia_check_extensions:
                            neo_found_matches.append(found_match)
                    found_matches = sorted(neo_found_matches)
                    del neo_found_matches
                else:
                    found_matches = sorted([found_match for found_match in found_matches if found_match.lower()[found_match.rfind('.')+1:] in check_type])
            if not len(found_matches):
                if self.chloe_vocalization:
                    playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
                if return_tuple:
                    return ()
                return None
        else:
            if self.chloe_vocalization:
                playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])
            if return_tuple:
                return ()
            return None

        try: del found_name_matches
        except NameError: pass

        if valid_size_query_input:
            found_matches = self.simplifyResultsViaSize(found_matches,size_tester,og_check_type,terminal_progress_display)

        if save_to_file and len((found_matches := tuple(found_matches))):
            genSearchQueryResultFile(found_matches,output_file_type,output_location,output_name,csv_field_size_limit,csv_delimiter,overwriteOutput,set(self.image_types),force_file_generation,input_to_continue,grace_timer)

        if self.chloe_vocalization:
            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])

        if return_tuple:
            return found_matches

        return None


    def clearSearchQueryMemory(self) -> None:

        if exists((search_results_folder := f'{self.db_path}/_terms_searched')):
            rmtree(search_results_folder)
            mkdir(search_results_folder)

        return None


    def simplifyResultsViaSize(self, found_matches : tuple | list, size_tester : tuple, check_type : list | tuple | set | str, terminal_progress_display : bool) -> tuple:

        groupings = {}
        for found_match in tuple(found_matches):
            if (loko := self.crintum_pointer[found_match[:found_match.rfind('\\')].replace('\\','/')]) in groupings.keys():
                groupings[loko].add("%s_%s" % (found_match[found_match.rfind('\\')+1:found_match.rfind('.')],found_match[found_match.rfind('.')+1:]))
            else:
                groupings[loko] = {"%s_%s" % (found_match[found_match.rfind('\\')+1:found_match.rfind('.')],found_match[found_match.rfind('.')+1:])}
        try: del loko
        except NameError: pass
        found_matches = []
        if tqdm_imported:
            iterator = tqdm(tuple(groupings.keys()), disable = not terminal_progress_display, desc = f"Removing Matches that do not satisfy Size Query")
        else:
            iterator = tuple(groupings.keys())
        if isinstance(check_type,str):
            match (check_type := check_type.strip().lower()):
                case 'all' | 'any' | 'every':
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_metadata.txt' in (items := {item for item in tuple(zf.namelist()) if not '/' in item}):
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = tuple(decodeZipTxtLine(line).split('|'))
                                        if line[0] in groupings[used_name]:
                                            size_bytes = int(line[4])
                                            if any([test.range_check(size_bytes) for test in size_tester]):
                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                            if '_alia_dosieroj.txt' in items:
                                with zf.open('_alia_dosieroj.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = tuple(decodeZipTxtLine(line).split('|'))
                                        if line[0] in groupings[used_name]:
                                            size_bytes = int(line[4])
                                            if any([test.range_check(size_bytes) for test in size_tester]):
                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                case 'txt' | 'log' | 'bin' | 'pdf' | 'doc' | 'shp' | 'img':
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            with zf.open('_metadata.txt') as tf:
                                if not (line := tf.readline()):
                                    break
                                line = tuple(decodeZipTxtLine(line).split('|'))
                                if line[0] in groupings[used_name]:
                                    size_bytes = int(line[4])
                                    if any([test.range_check(size_bytes) for test in size_tester]):
                                        found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                case 'gdb':
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            for gdb_item in tuple([item for item in tuple(groupings[used_name]) if item.lower().endswith('_gdb')]):
                                size_bytes = 0
                                with zf.open(f'{gdb_item}_gdb_metadata.txt') as tf:
                                    line = tf.readline()
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        size_bytes += int(decodeZipTxtLine(line).split('|')[3])
                                if any([test.range_check(size_bytes) for test in size_tester]):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                case _:
                    # ALIA
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            with zf.open('_alia_dosieroj.txt') as tf:
                                while True:
                                    if not (line := tf.readline()):
                                        break
                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                    if line[0] in groupings[used_name]:
                                        size_bytes = int(line[4])
                                        if any([test.range_check(size_bytes) for test in size_tester]):
                                            found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
        else:
            check_type = list(check_type)
            for n in range(len(check_type)):
                check_type[n] = check_type[n].strip().lower()
            check_type = set(check_type)
            _metadata_items_included = False
            for item in ('bin','txt','log','pdf','doc','shp','img'):
                if item in check_type:
                    _metadata_items_included = True
                    break
            if _metadata_items_included:
                if 'gdb' in check_type:
                    if 'alia' in check_type:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_metadata.txt' in (items := {item for item in tuple(zf.namelist()) if not '/' in item}):
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = tuple(decodeZipTxtLine(line).split('|'))
                                        if line[0] in groupings[used_name]:
                                            size_bytes = int(line[4])
                                            if any([test.range_check(size_bytes) for test in size_tester]):
                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                            if '_alia_dosieroj.txt' in items:
                                with zf.open('_alia_dosieroj.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = tuple(decodeZipTxtLine(line).split('|'))
                                        if line[0] in groupings[used_name]:
                                            size_bytes = int(line[4])
                                            if any([test.range_check(size_bytes) for test in size_tester]):
                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                            for gdb_item in tuple([item for item in tuple(groupings[used_name]) if item.lower().endswith('_gdb')]):
                                size_bytes = 0
                                with zf.open(f'{gdb_item}_gdb_metadata.txt') as tf:
                                    line = tf.readline()
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        size_bytes += int(decodeZipTxtLine(line).split('|')[3])
                                if any([test.range_check(size_bytes) for test in size_tester]):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                    else:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_metadata.txt' in {item for item in tuple(zf.namelist()) if not '/' in item and item.lower().endswith('_metadata.txt')}:
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = tuple(decodeZipTxtLine(line).split('|'))
                                        if line[0] in groupings[used_name]:
                                            size_bytes = int(line[4])
                                            if any([test.range_check(size_bytes) for test in size_tester]):
                                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                            for gdb_item in tuple([item for item in tuple(groupings[used_name]) if item.lower().endswith('_gdb')]):
                                size_bytes = 0
                                with zf.open(f'{gdb_item}_gdb_metadata.txt') as tf:
                                    line = tf.readline()
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        size_bytes += int(decodeZipTxtLine(line).split('|')[3])
                                if any([test.range_check(size_bytes) for test in size_tester]):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                elif 'alia' in check_type:
                    with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                        if '_metadata.txt' in (items := {item for item in tuple(zf.namelist()) if not '/' in item}):
                            with zf.open('_metadata.txt') as tf:
                                while True:
                                    if not (line := tf.readline()):
                                        break
                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                    if line[0] in groupings[used_name]:
                                        size_bytes = int(line[4])
                                        if any([test.range_check(size_bytes) for test in size_tester]):
                                            found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                        if '_alia_dosieroj.txt' in items:
                            with zf.open('_alia_dosieroj.txt') as tf:
                                while True:
                                    if not (line := tf.readline()):
                                        break
                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                    if line[0] in groupings[used_name]:
                                        size_bytes = int(line[4])
                                        if any([test.range_check(size_bytes) for test in size_tester]):
                                            found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                else:
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            with zf.open('_metadata.txt') as tf:
                                while True:
                                    if not (line := tf.readline()):
                                        break
                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                    if line[0] in groupings[used_name]:
                                        size_bytes = int(line[4])
                                        if any([test.range_check(size_bytes) for test in size_tester]):
                                            found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
            elif 'gdb' in check_type:
                if 'alia' in check_type:
                    with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                        if '_alia_dosieroj.txt' in {item for item in tuple(zf.namelist()) if not '/' in item}:
                            with zf.open('_alia_dosieroj.txt') as tf:
                                while True:
                                    if not (line := tf.readline()):
                                        break
                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                    if line[0] in groupings[used_name]:
                                        size_bytes = int(line[4])
                                        if any([test.range_check(size_bytes) for test in size_tester]):
                                            found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                        for gdb_item in tuple([item for item in tuple(groupings[used_name]) if item.lower().endswith('_gdb')]):
                            size_bytes = 0
                            with zf.open(f'{gdb_item}_gdb_metadata.txt') as tf:
                                line = tf.readline()
                                while True:
                                    if not (line := tf.readline()):
                                        break
                                    size_bytes += int(decodeZipTxtLine(line).split('|')[3])
                            if any([test.range_check(size_bytes) for test in size_tester]):
                                found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
                else:
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            for gdb_item in tuple([item for item in tuple(groupings[used_name]) if item.lower().endswith('_gdb')]):
                                size_bytes = 0
                                with zf.open(f'{gdb_item}_gdb_metadata.txt') as tf:
                                    line = tf.readline()
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        size_bytes += int(decodeZipTxtLine(line).split('|')[3])
                                if any([test.range_check(size_bytes) for test in size_tester]):
                                    found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))
            else:
                # ALIA
                for used_name in iterator:
                    with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                        with zf.open('_alia_dosieroj.txt') as tf:
                            while True:
                                if not (line := tf.readline()):
                                    break
                                line = tuple(decodeZipTxtLine(line).split('|'))
                                if line[0] in groupings[used_name]:
                                    size_bytes = int(line[4])
                                    if any([test.range_check(size_bytes) for test in size_tester]):
                                        found_matches.append("%s\\%s.%s" % (self.path_pointer[used_name].replace('/','\\'),line[0][:line[0].rfind('_')],line[0][line[0].rfind('_')+1:]))

        if self.chloe_vocalization:
            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])

        return tuple(found_matches)


    def findAllDuplicates(self, include_other_entities : bool = False, return_tuple : bool = False, save_to_file : bool = False, output_file_type : str = 'excel', output_location : str | None = None, output_name : str | None = None, overwriteOutput : bool = False, force_file_generation : bool = True, input_to_continue : bool = False, grace_timer : int = 120, csv_field_size_limit : int = 131_072, csv_delimiter : str = ',', terminal_progress_display : bool = False) -> None | tuple[tuple]:
        '''
        Check items of matching type against each other and can optionally be
        outputted and viewed by the user.
        '''

        output_file_type = output_file_type.lower().strip()
        output_file_type = output_file_type.replace(' ','')

        if not output_file_type in {'excel','xlsx','csv','text','txt','log'}:
            output_file_type = 'excel'

        if output_name is None:
            output_name = randstr()
        elif not len((output_name := fileNameFixer(output_name))):
            output_name = randstr()

        two_part_line_metadata = {'PDF','BIN','DOC'}

        checked = set() ; found_duplicates = []
        db_names = list(self.used_names)
        # exclude zip files that only contain '_alia_dosieroj.txt'
        for db_name in tuple(db_names):
            with ZipFile(f'{self.db_path}/{db_name}.zip') as zf:
                if not len([item for item in tuple(zf.namelist()) if not '/' in item and item.endswith('_metadata.txt')]):
                    db_names.remove(db_name)
        num_dbs = len((db_names := tuple(db_names)))
        if tqdm_imported:
            if terminal_progress_display:
                sys_clear()
            iterator = tqdm(range(num_dbs-1), disable = not terminal_progress_display, desc = f"Checking for duplicates in {self.database_name}")
        else:
            iterator = range(num_dbs-1)
        # This enables greater redundancy reduction.
        type_checker = {"TXT":set(),"LOG":set(),"BIN":set(),"IMG":set(),"SHP":set(),"DOC":set(),"PDF":set(),"GDB":set()}
        for db_name in db_names:
            with ZipFile(f"{self.db_path}/{db_name}.zip") as zf:
                if '_metadata.txt' in (metadata_files := [item for item in tuple(zf.namelist()) if not '/' in item and item.endswith('_metadata.txt')]):
                    with zf.open('_metadata.txt') as tf:
                        while True:
                            if not (line := tf.readline()):
                                break
                            line = decodeZipTxtLine(line).split('|')
                            type_checker[line[1]].add(db_name)
                    metadata_files.remove('_metadata.txt')
                for metadata_file in (metadata_files := tuple(metadata_files)):
                    if metadata_file.endswith('_gdb_metadata.txt'):
                        type_checker['GDB'].add(db_name)
                        break
        try: del metadata_files
        except NameError: pass
        # This enables even greater redundancy reduction.
        line_num_checker = {}
        for db_name in db_names:
            with ZipFile(f"{self.db_path}/{db_name}.zip") as zf:
                if '_metadata.txt' in (metadata_files := [item for item in tuple(zf.namelist()) if not '/' in item and item.endswith('_metadata.txt')]):
                    with zf.open('_metadata.txt') as tf:
                        while True:
                            if not (line := tf.readline()):
                                break
                            line = decodeZipTxtLine(line).split('|')
                            if line[1] in two_part_line_metadata:
                                if not f'{line[5]}|{line[6]}|{line[1]}' in line_num_checker.keys():
                                    line_num_checker[f'{line[5]}|{line[6]}|{line[1]}'] = {db_name}
                                else:
                                    line_num_checker[f'{line[5]}|{line[6]}|{line[1]}'].add(db_name)
                            else:
                                if not f"{line[5]}|{line[1]}" in line_num_checker.keys():
                                    line_num_checker[f"{line[5]}|{line[1]}"] = {db_name}
                                else:
                                    line_num_checker[f"{line[5]}|{line[1]}"].add(db_name)
                    metadata_files.remove('_metadata.txt')
                for metadata_file in (metadata_files := tuple(metadata_files)):
                    if metadata_file.lower().endswith('_gdb_metadata.txt'):
                        if (num_id := "|".join([gdb_item[gdb_item.rfind(" ")+1:] for gdb_item in tuple(decodeZipTxtLine(zf.open(metadata_file).readline()).split('|'))])) in line_num_checker.keys():
                            line_num_checker[num_id].add(db_name)
                        else:
                            line_num_checker[num_id] = {db_name}

        try: del line
        except NameError: pass

        for a in iterator:
            gdb_object_type_checker = {}
            gis_type_checker = {}
            current_db_name = db_names[a]
            current_entities = {} ; img_firstlines = {}
            with ZipFile(f'{self.db_path}/{current_db_name}.zip') as zf:
                if '_gis_object_type_ref.txt' in set((name_list := tuple(zf.namelist()))):
                    with zf.open('_gis_object_type_ref.txt') as tf:
                        while True:
                            if not (line := tf.readline()):
                                break
                            line = decodeZipTxtLine(line).split('|')
                            gis_type_checker[line[0]] = line[2]
                if '_metadata.txt' in (metadata_files := [item for item in name_list if not '/' in item and item.endswith("_metadata.txt")]):
                    with zf.open("_metadata.txt") as tf:
                        while True:
                            if not (entity := tf.readline()):
                                break
                            entity = decodeZipTxtLine(entity).split('|')
                            if f'{current_db_name}|{entity[0]}' in checked:
                                checked.remove(f'{current_db_name}|{entity[0]}')
                                continue
                            if entity[1] in current_entities.keys():
                                if entity[1] in two_part_line_metadata:
                                    if f'{entity[5]}|{entity[6]}' in current_entities[entity[1]].keys():
                                        current_entities[entity[1]][f'{entity[5]}|{entity[6]}'].append(entity[0])
                                    else:
                                        current_entities[entity[1]][f'{entity[5]}|{entity[6]}'] = [entity[0]]
                                else:
                                    if entity[5] in current_entities[entity[1]].keys():
                                        current_entities[entity[1]][entity[5]].append(entity[0])
                                    else:
                                        current_entities[entity[1]][entity[5]] = [entity[0]]
                            else:
                                if entity[1] in two_part_line_metadata:
                                    current_entities[entity[1]] = {f'{entity[5]}|{entity[6]}' : [entity[0]]}
                                else:
                                    current_entities[entity[1]] = {entity[5] : [entity[0]]}
                    metadata_files.remove('_metadata.txt')
                if len((metadata_files := tuple(metadata_files))):
                    current_entities['GDB'] = {}
                    for metadata_file in metadata_files:
                        if metadata_file.lower().endswith('_gdb_metadata.txt'):
                            gdb_object_type_checker[metadata_file[:-13]] = {}
                            blank_txt = True
                            with zf.open(f"{metadata_file[:-13]}_item_types.txt") as tf:
                                while True:
                                    if not (line := tf.readline()):
                                        break
                                    line = decodeZipTxtLine(line).split('|')
                                    blank_txt = False
                                    gdb_object_type_checker[metadata_file[:-13]][line[0]] = line[1]
                            if blank_txt:
                                gdb_object_type_checker[metadata_file[:-13]] = None
                            current_entities['GDB'][metadata_file[:metadata_file.rfind('_')]] = {item[:item.rfind(" ")] : item[item.rfind(' ')+1:] for item in decodeZipTxtLine(zf.open(metadata_file).readline()).split('|')}
                    if len(current_entities['GDB'].keys()):
                        del current_entities['GDB']
                if 'IMG' in current_entities.keys():
                    with zf.open('_firstline_image_files.txt') as tf:
                        while True:
                            if not (line := tf.readline()):
                                break
                            line = decodeZipTxtLine(line)
                            img_firstlines[line[:line.rfind(' ')]] = line[line.rfind(' ')+1:]
                try: del metadata_files
                except NameError: pass
                for current_entity_type in tuple(current_entities.keys()):
                    if current_entity_type == 'GDB':
                        num_current_gdbs = len((current_gdbs := tuple(current_entities[current_entity_type].keys())))
                        for b in range(num_current_gdbs-1):
                            current_gdb_item_type = gdb_object_type_checker[current_gdbs[b]]
                            if f"{current_db_name}|{current_gdbs[b]}" in checked:
                                checked.remove(f'{current_db_name}|{current_gdbs[b]}')
                                continue
                            current_gdb_num_id = '|'.join([current_entities[current_entity_type][current_gdbs[b]][gdb_item] for gdb_item in tuple(current_entities[current_entity_type][current_gdbs[b]].keys())])
                            current_gdb_name_id = '|'.join([gdb_item for gdb_item in tuple(current_entities[current_entity_type][current_gdbs[b]].keys())])
                            found_duplicates.append([f'{current_db_name}|{current_gdbs[b]}'])
                            checked.add(f'{current_db_name}|{current_gdbs[b]}')
                            for c in range(b+1,num_current_gdbs):
                                if current_gdb_item_type != gdb_object_type_checker[current_gdbs[c]]:
                                    continue
                                if f'{current_db_name}|{current_gdbs[c]}' in checked or current_gdb_num_id != '|'.join([current_entities[current_entity_type][current_gdbs[c]][gdb_item] for gdb_item in tuple(current_entities[current_entity_type][current_gdbs[c]].keys())]) or current_gdb_name_id != '|'.join([gdb_item for gdb_item in tuple(current_entities[current_entity_type][current_gdbs[c]].keys())]):
                                    continue
                                duplicate_match = True
                                for gdb_item in tuple(current_gdb_name_id.split('|')):
                                    current_lines = []
                                    with zf.open(f"{current_gdbs[b]}/{gdb_item}.txt") as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            current_lines.append(decodeZipTxtLine(line))
                                    num_lines = len((current_lines := tuple(current_lines)))
                                    other_lines = []
                                    with zf.open(f"{current_gdbs[c]}/{gdb_item}.txt") as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            other_lines.append(decodeZipTxtLine(line))
                                    try: del line
                                    except NameError: pass
                                    other_lines = tuple(other_lines)
                                    for d in range(num_lines):
                                        if current_lines[d] != other_lines[d]:
                                            duplicate_match = False
                                            break
                                if duplicate_match:
                                    found_duplicates[-1].append(f'{current_db_name}|{current_gdbs[c]}')
                                    checked.add(f'{current_db_name}|{current_gdbs[c]}')
                            for c in range(a+1,num_dbs):
                                if not (other_db_name := db_names[c]) in type_checker['GDB'] or not other_db_name in line_num_checker[current_gdb_num_id]:
                                    continue
                                other_entities = {} ; other_gdb_item_type_checker = {}
                                with ZipFile(f"{self.db_path}/{other_db_name}.zip") as zf2:
                                    if '_metadata.txt' in (metadata_files := [item for item in tuple(zf2.namelist()) if not '/' in item and item.endswith("_metadata.txt")]):
                                        metadata_files.remove('_metadata.txt')
                                    if len((metadata_files := tuple(metadata_files))):
                                        for metadata_file in metadata_files:
                                            if not metadata_file.lower().endswith('_gdb_metadata.txt'):
                                                continue
                                            current_gdb = metadata_file[:metadata_file.rfind('_')]
                                            other_gdb_item_type_checker[current_gdb] = {}
                                            with zf2.open(f'{current_gdb}_item_types.txt') as tf2:
                                                blank_txt = True
                                                while True:
                                                    if not (line := tf2.readline()):
                                                        break
                                                    line = decodeZipTxtLine(line).split('|')
                                                    blank_txt = False
                                                    other_gdb_item_type_checker[current_gdb][line[0]] = line[1]
                                            if blank_txt:
                                                other_gdb_item_type_checker[current_gdb] = None
                                            if other_gdb_item_type_checker[current_gdb] != current_gdb_item_type:
                                                continue
                                            if not f'{other_db_name}|{current_gdb}' in checked:
                                                other_entities[current_gdb] = {item[:item.rfind(" ")] : item[item.rfind(" ")+1:] for item in decodeZipTxtLine(zf2.open(metadata_file).readline()).split('|')}
                                try: del metadata_files
                                except NameError: pass
                                try: del current_gdb
                                except NameError: pass
                                for other_entity in tuple(other_entities.keys()):
                                    other_gdb_num_id = '|'.join([other_entities[other_entity][item] for item in other_entities[other_entity].keys()])
                                    other_gdb_name_id = '|'.join([item for item in other_entities[other_entity].keys()])
                                    if other_gdb_num_id == current_gdb_num_id and other_gdb_name_id == current_gdb_name_id:
                                        duplicate_match = True
                                        for gdb_item in tuple(other_gdb_name_id.split('|')):
                                            current_lines = []
                                            with zf.open(f'{current_gdbs[b]}/{gdb_item}.txt') as tf:
                                                while True:
                                                    if not (line := tf.readline()):
                                                        break
                                                    current_lines.append(line)
                                            num_lines = len((current_lines := tuple(current_lines)))
                                            other_lines = []
                                            with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf2:
                                                with zf2.open(f'{other_entity}/{gdb_item}.txt') as tf:
                                                    while True:
                                                        if not (line := tf.readline()):
                                                            break
                                                        other_lines.append(line)
                                            other_lines = tuple(other_lines)
                                            for d in range(num_lines):
                                                if current_lines[d] != other_lines[d]:
                                                    duplicate_match = False
                                                    break
                                            if not duplicate_match:
                                                break
                                        if duplicate_match:
                                            found_duplicates[-1].append(f'{other_db_name}|{other_entity}')
                                            checked.add(f'{other_db_name}|{other_entity}')
                            if len(found_duplicates[-1]) == 1:
                                del found_duplicates[-1]
                            else:
                                found_duplicates[-1] = tuple(found_duplicates[-1])
                            for type_shorthand in type_checker.keys():
                                if current_db_name in type_checker[type_shorthand]:
                                    type_checker[type_shorthand].remove(current_db_name)
                        continue
                    nums = tuple(current_entities[current_entity_type].keys())
                    for b in range(len(nums)):
                        num_items = len((items := tuple(current_entities[current_entity_type][nums[b]])))
                        for c in range(num_items-1):
                            if f'{current_db_name}|{items[c]}' in checked:
                                checked.remove(f'{current_db_name}|{items[c]}')
                                continue
                            found_duplicates.append([f'{current_db_name}|{items[c]}'])
                            checked.add(f'{current_db_name}|{items[c]}')
                            match current_entity_type:
                                case 'TXT':
                                    current_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'_txt_files/{items[c]}.txt').readlines())])
                                    current_line_count = int(nums[b])
                                    for d in range(c+1,num_items):
                                        if f'{current_db_name}|{items[d]}' in checked:
                                            checked.remove(f'{current_db_name}|{items[d]}')
                                            continue
                                        other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'_txt_files/{items[d]}.txt').readlines())])
                                        duplicate_match = True
                                        for e in range(current_line_count):
                                            if current_lines[e] != other_lines[e]:
                                                duplicate_match = False
                                                break
                                        del other_lines
                                        if duplicate_match:
                                            found_duplicates[-1].append(f'{current_db_name}|{items[d]}')
                                            checked.add(f'{current_db_name}|{items[d]}')
                                    for d in range(a+1,num_dbs):
                                        if not (other_db_name := db_names[d]) in type_checker['TXT'] or not other_db_name in line_num_checker[f'{current_line_count}|TXT']:
                                            continue
                                        relevant_entities = []
                                        with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf2:
                                            if not '_metadata.txt' in set(zf2.namelist()):
                                                continue
                                            with zf2.open('_metadata.txt') as tf:
                                                while True:
                                                    if not (line := tf.readline()):
                                                        break
                                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                                    if line[1] == 'TXT':
                                                        if int(line[5]) == current_line_count:
                                                            if not f"{other_db_name}|{line[0]}" in checked:
                                                                relevant_entities.append(line[0])
                                            for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                                                other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f'_txt_files/{relevant_entity}.txt').readlines())])
                                                duplicate_match = True
                                                for f in range(current_line_count):
                                                    if current_lines[f] != other_lines[f]:
                                                        duplicate_match = False
                                                        break
                                                del other_lines
                                                if duplicate_match:
                                                    found_duplicates[-1].append(f'{other_db_name}|{relevant_entity}')
                                                    checked.add(f'{other_db_name}|{relevant_entity}')
                                case 'LOG':
                                    current_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'_log_files/{items[c]}.log').readlines())])
                                    current_line_count = int(nums[b])
                                    for d in range(c+1,num_items):
                                        if f'{current_db_name}|{items[d]}' in checked:
                                            checked.remove(f'{current_db_name}|{items[d]}')
                                            continue
                                        other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'_log_files/{items[d]}.log').readlines())])
                                        duplicate_match = True
                                        for e in range(current_line_count):
                                            if current_lines[e] != other_lines[e]:
                                                duplicate_match = False
                                                break
                                        del other_lines
                                        if duplicate_match:
                                            found_duplicates[-1].append(f'{current_db_name}|{items[d]}')
                                            checked.add(f'{current_db_name}|{items[d]}')
                                    for d in range(a+1,num_dbs):
                                        if not (other_db_name := db_names[d]) in type_checker['LOG'] or not other_db_name in line_num_checker[f'{current_line_count}|LOG']:
                                            continue
                                        relevant_entities = []
                                        with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf2:
                                            if not '_metadata.txt' in set(zf2.namelist()):
                                                continue
                                            with zf2.open('_metadata.txt') as tf:
                                                while True:
                                                    if not (line := tf.readline()):
                                                        break
                                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                                    if line[1] == 'LOG':
                                                        if int(line[5]) == current_line_count:
                                                            if not f"{other_db_name}|{line[0]}" in checked:
                                                                relevant_entities.append(line[0])
                                            for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                                                other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f'_log_files/{relevant_entity}.log').readlines())])
                                                duplicate_match = True
                                                for f in range(current_line_count):
                                                    if current_lines[f] != other_lines[f]:
                                                        duplicate_match = False
                                                        break
                                                del other_lines
                                                if duplicate_match:
                                                    found_duplicates[-1].append(f'{other_db_name}|{relevant_entity}')
                                                    checked.add(f'{other_db_name}|{relevant_entity}')
                                case 'BIN':
                                    current_lines = [] ; current_line_count = []
                                    if nums[b][:nums[b].find('|')] == '0':
                                        current_lines.append(None)
                                        current_line_count.append(0)
                                    else:
                                        current_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[c]}/bin_extracted_text.txt').readlines())]))
                                        current_line_count.append(len(current_lines[0]))
                                    if nums[b][nums[b].find('|')+1:] == '0':
                                        current_lines.append(None)
                                        current_line_count.append(0)
                                    else:
                                        current_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[c]}/bin_nums.txt').readlines())]))
                                        current_line_count.append(len(current_lines[1]))
                                    if current_line_count[0] == 0 and current_line_count[1] == 0:
                                        del found_duplicates[-1]
                                        continue
                                    current_lines = tuple(current_lines) ; current_line_count = tuple(current_line_count)
                                    for d in range(c+1,num_items):
                                        if f'{current_db_name}|{items[d]}' in checked:
                                            checked.remove(f'{current_db_name}|{items[d]}')
                                            continue
                                        other_lines = [] ; other_line_count = []
                                        if nums[b][:nums[b].find('|')] == '0':
                                            other_lines.append(None)
                                            other_line_count.append(0)
                                        else:
                                            other_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[d]}/bin_extracted_text.txt').readlines())]))
                                            other_line_count.append(len(other_lines[0]))
                                        if nums[b][nums[b].find('|')+1:] == '0':
                                            other_lines.append(None)
                                            other_line_count.append(0)
                                        else:
                                            other_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[d]}/bin_nums.txt').readlines())]))
                                            other_line_count.append(len(other_lines[1]))
                                        duplicate_match = True
                                        for e in range(current_line_count[0]):
                                            if current_lines[0][e] != other_lines[0][e]:
                                                duplicate_match = False
                                                break
                                        if duplicate_match:
                                            for e in range(current_line_count[1]):
                                                if current_lines[1][e] != other_lines[1][e]:
                                                    duplicate_match = False
                                                    break
                                        if duplicate_match:
                                            found_duplicates[-1].append(f'{current_db_name}|{items[d]}')
                                            checked.add(f'{current_db_name}|{items[d]}')
                                    for d in range(a+1,num_dbs):
                                        if not (other_db_name := db_names[d]) in type_checker['BIN'] or not other_db_name in line_num_checker[f'{current_line_count[0]}|{current_line_count[1]}|BIN']:
                                            continue
                                        relevant_entities = []
                                        with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf2:
                                            if not '_metadata.txt' in set(zf2.namelist()):
                                                continue
                                            with zf2.open('_metadata.txt') as tf:
                                                while True:
                                                    if not (line := tf.readline()):
                                                        break
                                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                                    if line[1] == 'BIN':
                                                        if f"{line[5]}|{line[6]}" == f"{current_line_count[0]}|{current_line_count[1]}":
                                                            if not f"{other_db_name}|{line[0]}" in checked:
                                                                relevant_entities.append(line[0])
                                            for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                                                duplicate_match = True
                                                if current_line_count[0]:
                                                    other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f"{relevant_entity}/bin_extracted_text.txt").readlines())])
                                                    for f in range(current_line_count[0]):
                                                        if current_lines[0][f] != other_lines[f]:
                                                            duplicate_match = False
                                                            break
                                                if not duplicate_match:
                                                    continue
                                                if current_line_count[1]:
                                                    other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f"{relevant_entity}/bin_nums.txt").readlines())])
                                                    for f in range(current_line_count[1]):
                                                        if current_lines[1][f] != other_lines[f]:
                                                            duplicate_match = False
                                                            break
                                                if duplicate_match:
                                                    found_duplicates[-1].append(f'{other_db_name}|{relevant_entity}')
                                                    checked.add(f'{other_db_name}|{relevant_entity}')
                                case 'IMG':
                                    current_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'_images/{items[c]}.txt').readlines())])
                                    current_line_count = int(nums[b])
                                    current_firstline = img_firstlines[items[c]]
                                    for d in range(c+1,num_items):
                                        if current_firstline != img_firstlines[items[d]]:
                                            continue
                                        other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'_images/{items[d]}.txt').readlines())])
                                        duplicate_match = True
                                        for e in range(current_line_count):
                                            if current_lines[e] != other_lines[e]:
                                                duplicate_match = False
                                                break
                                        del other_lines
                                        if duplicate_match:
                                            found_duplicates[-1].append(f'{current_db_name}|{items[d]}')
                                            checked.add(f'{current_db_name}|{items[d]}')
                                    for d in range(a+1,num_dbs):
                                        if not (other_db_name := db_names[d]) in type_checker['IMG'] or not other_db_name in line_num_checker[f'{current_line_count}|IMG']:
                                            continue
                                        relevant_entities = []
                                        other_img_firstlines = {}
                                        with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf2:
                                            if not '_metadata.txt' in set(zf2.namelist()):
                                                continue
                                            with zf2.open('_firstline_image_files.txt') as tf:
                                                while True:
                                                    if not (line := tf.readline()):
                                                        break
                                                    line = decodeZipTxtLine(line)
                                                    other_img_firstlines[line[:line.rfind(' ')]] = line[line.rfind(' ')+1:]
                                            with zf2.open('_metadata.txt') as tf:
                                                while True:
                                                    if not (line := tf.readline()):
                                                        break
                                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                                    if line[1] == 'IMG':
                                                        if other_img_firstlines[line[0]] == current_firstline:
                                                            if int(line[5]) == current_line_count:
                                                                if not f"{other_db_name}|{line[0]}" in checked:
                                                                    relevant_entities.append(line[0])
                                            try: del other_img_firstlines
                                            except NameError: pass
                                            for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                                                other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f'_images/{relevant_entity}.txt').readlines())])
                                                duplicate_match = True
                                                for f in range(current_line_count):
                                                    if current_lines[f] != other_lines[f]:
                                                        duplicate_match = False
                                                        break
                                                del other_lines
                                                if duplicate_match:
                                                    found_duplicates[-1].append(f'{other_db_name}|{relevant_entity}')
                                                    checked.add(f'{other_db_name}|{relevant_entity}')
                                case 'SHP':
                                    current_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'_shp_files/{items[c]}.txt').readlines())])
                                    current_line_count = int(nums[b])
                                    current_gis_ref_type = gis_type_checker[items[c]]
                                    for d in range(c+1,num_items):
                                        if f'{current_db_name}|{items[d]}' in checked:
                                            checked.remove(f'{current_db_name}|{items[d]}')
                                            continue
                                        other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'_shp_files/{items[d]}.txt').readlines())])
                                        if current_gis_ref_type == gis_type_checker[items[d]]:
                                            duplicate_match = True
                                            for e in range(current_line_count):
                                                if current_lines[e] != other_lines[e]:
                                                    duplicate_match = False
                                                    break
                                            del other_lines
                                            if duplicate_match:
                                                found_duplicates[-1].append(f'{current_db_name}|{items[d]}')
                                                checked.add(f'{current_db_name}|{items[d]}')
                                        for e in range(a+1,num_dbs):
                                            if not (other_db_name := db_names[e]) in type_checker['SHP'] or not other_db_name in line_num_checker[f'{current_line_count}|SHP']:
                                                continue
                                            relevant_entities = []
                                            other_gis_type_checker = {}
                                            with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf2:
                                                if not '_metadata.txt' in set(zf2.namelist()):
                                                    continue
                                                # assumed to exist
                                                with zf2.open('_gis_object_type_ref.txt') as tf:
                                                    while True:
                                                        if not (line := tf.readline()):
                                                            break
                                                        line = decodeZipTxtLine(line).split('|')
                                                        other_gis_type_checker[line[0]] = line[2]
                                                with zf2.open('_metadata.txt') as tf:
                                                    while True:
                                                        if not (line := tf.readline()):
                                                            break
                                                        line = tuple(decodeZipTxtLine(line).split('|'))
                                                        if line[1] == 'SHP':
                                                            if int(line[5]) == current_line_count and current_gis_ref_type == other_gis_type_checker[line[0]]:
                                                                if not f"{other_db_name}|{line[0]}" in checked:
                                                                    relevant_entities.append(line[0])
                                                for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                                                    other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f'_shp_files/{relevant_entity}.txt').readlines())])
                                                    duplicate_match = True
                                                    for f in range(current_line_count):
                                                        if current_lines[f] != other_lines[f]:
                                                            duplicate_match = False
                                                            break
                                                    del other_lines
                                                    if duplicate_match:
                                                        found_duplicates[-1].append(f'{other_db_name}|{relevant_entity}')
                                                        checked.add(f'{other_db_name}|{relevant_entity}')
                                case 'DOC':
                                    current_lines = [] ; current_line_count = []
                                    if nums[b][:nums[b].find('|')] == '0':
                                        current_lines.append(None)
                                        current_line_count.append(0)
                                    else:
                                        current_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[c]}/doc_extracted_text.txt').readlines())]))
                                        current_line_count.append(len(current_lines[0]))
                                    if nums[b][nums[b].find('|')+1:] == '0':
                                        current_lines.append(None)
                                        current_line_count.append(0)
                                    else:
                                        current_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[c]}/image_histogram_data.txt').readlines())]))
                                        current_line_count.append(len(current_lines[1]))
                                    if current_line_count[0] == 0 and current_line_count[1] == 0:
                                        del found_duplicates[-1]
                                        continue
                                    current_lines = tuple(current_lines) ; current_line_count = tuple(current_line_count)
                                    for d in range(c+1,num_items):
                                        if f'{current_db_name}|{items[d]}' in checked:
                                            checked.remove(f'{current_db_name}|{items[d]}')
                                            continue
                                        other_lines = [] ; other_line_count = []
                                        if nums[b][:nums[b].find('|')] == '0':
                                            other_lines.append(None)
                                            other_line_count.append(0)
                                        else:
                                            other_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[d]}/doc_extracted_text.txt').readlines())]))
                                            other_line_count.append(len(other_lines[0]))
                                        if nums[b][nums[b].find('|')+1:] == '0':
                                            other_lines.append(None)
                                            other_line_count.append(0)
                                        else:
                                            other_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[d]}/image_histogram_data.txt').readlines())]))
                                            other_line_count.append(len(other_lines[1]))
                                        duplicate_match = True
                                        for e in range(current_line_count[0]):
                                            if current_lines[0][e] != other_lines[0][e]:
                                                duplicate_match = False
                                                break
                                        if duplicate_match:
                                            for e in range(current_line_count[1]):
                                                if current_lines[1][e] != other_lines[1][e]:
                                                    duplicate_match = False
                                                    break
                                        if duplicate_match:
                                            found_duplicates[-1].append(f'{current_db_name}|{items[d]}')
                                            checked.add(f'{current_db_name}|{items[d]}')
                                    for d in range(a+1,num_dbs):
                                        if not (other_db_name := db_names[d]) in type_checker['DOC'] or not other_db_name in line_num_checker[f'{current_line_count[0]}|{current_line_count[1]}|DOC']:
                                            continue
                                        relevant_entities = []
                                        with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf2:
                                            if not '_metadata.txt' in set(zf2.namelist()):
                                                continue
                                            with zf2.open('_metadata.txt') as tf:
                                                while True:
                                                    if not (line := tf.readline()):
                                                        break
                                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                                    if line[1] == 'DOC':
                                                        if f"{line[5]}|{line[6]}" == f"{current_line_count[0]}|{current_line_count[1]}":
                                                            if not f"{other_db_name}|{line[0]}" in checked:
                                                                relevant_entities.append(line[0])
                                            for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                                                duplicate_match = True
                                                if current_line_count[0]:
                                                    other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f"{relevant_entity}/doc_extracted_text.txt").readlines())])
                                                    for f in range(current_line_count[0]):
                                                        if current_lines[0][f] != other_lines[f]:
                                                            duplicate_match = False
                                                            break
                                                if not duplicate_match:
                                                    continue
                                                if current_line_count[1]:
                                                    other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f"{relevant_entity}/image_histogram_data.txt").readlines())])
                                                    for f in range(current_line_count[1]):
                                                        if current_lines[1][f] != other_lines[f]:
                                                            duplicate_match = False
                                                            break
                                                if duplicate_match:
                                                    found_duplicates[-1].append(f'{other_db_name}|{relevant_entity}')
                                                    checked.add(f'{other_db_name}|{relevant_entity}')
                                case 'PDF':
                                    current_lines = [] ; current_line_count = []
                                    if nums[b][:nums[b].find('|')] == '0':
                                        current_lines.append(None)
                                        current_line_count.append(0)
                                    else:
                                        current_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[c]}/pdf_extracted_text.txt').readlines())]))
                                        current_line_count.append(len(current_lines[0]))
                                    if nums[b][nums[b].find('|')+1:] == '0':
                                        current_lines.append(None)
                                        current_line_count.append(0)
                                    else:
                                        current_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[c]}/image_histogram_data.txt').readlines())]))
                                        current_line_count.append(len(current_lines[1]))
                                    if current_line_count[0] == 0 and current_line_count[1] == 0:
                                        del found_duplicates[-1]
                                        continue
                                    current_lines = tuple(current_lines) ; current_line_count = tuple(current_line_count)
                                    for d in range(c+1,num_items):
                                        if f'{current_db_name}|{items[d]}' in checked:
                                            checked.remove(f'{current_db_name}|{items[d]}')
                                            continue
                                        other_lines = [] ; other_line_count = []
                                        if nums[b][:nums[b].find('|')] == '0':
                                            other_lines.append(None)
                                            other_line_count.append(0)
                                        else:
                                            other_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[d]}/pdf_extracted_text.txt').readlines())]))
                                            other_line_count.append(len(other_lines[0]))
                                        if nums[b][nums[b].find('|')+1:] == '0':
                                            other_lines.append(None)
                                            other_line_count.append(0)
                                        else:
                                            other_lines.append(tuple([decodeZipTxtLine(line) for line in tuple(zf.open(f'{items[d]}/image_histogram_data.txt').readlines())]))
                                            other_line_count.append(len(other_lines[1]))
                                        duplicate_match = True
                                        for e in range(current_line_count[0]):
                                            if current_lines[0][e] != other_lines[0][e]:
                                                duplicate_match = False
                                                break
                                        if duplicate_match:
                                            for e in range(current_line_count[1]):
                                                if current_lines[1][e] != other_lines[1][e]:
                                                    duplicate_match = False
                                                    break
                                        if duplicate_match:
                                            found_duplicates[-1].append(f'{current_db_name}|{items[d]}')
                                            checked.add(f'{current_db_name}|{items[d]}')
                                    for d in range(a+1,num_dbs):
                                        if not (other_db_name := db_names[d]) in type_checker['PDF'] or not other_db_name in line_num_checker[f'{current_line_count[0]}|{current_line_count[1]}|PDF']:
                                            continue
                                        relevant_entities = []
                                        with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf2:
                                            if not '_metadata.txt' in set(zf2.namelist()):
                                                continue
                                            with zf2.open('_metadata.txt') as tf:
                                                while True:
                                                    if not (line := tf.readline()):
                                                        break
                                                    line = tuple(decodeZipTxtLine(line).split('|'))
                                                    if line[1] == 'PDF':
                                                        if f"{line[5]}|{line[6]}" == f"{current_line_count[0]}|{current_line_count[1]}":
                                                            if not f"{other_db_name}|{line[0]}" in checked:
                                                                relevant_entities.append(line[0])
                                            for relevant_entity in (relevant_entities := tuple(relevant_entities)):
                                                duplicate_match = True
                                                if current_line_count[0]:
                                                    other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f"{relevant_entity}/pdf_extracted_text.txt").readlines())])
                                                    for f in range(current_line_count[0]):
                                                        if current_lines[0][f] != other_lines[f]:
                                                            duplicate_match = False
                                                            break
                                                if not duplicate_match:
                                                    continue
                                                if current_line_count[1]:
                                                    other_lines = tuple([decodeZipTxtLine(line) for line in tuple(zf2.open(f"{relevant_entity}/image_histogram_data.txt").readlines())])
                                                    for f in range(current_line_count[1]):
                                                        if current_lines[1][f] != other_lines[f]:
                                                            duplicate_match = False
                                                            break
                                                if duplicate_match:
                                                    found_duplicates[-1].append(f'{other_db_name}|{relevant_entity}')
                                                    checked.add(f'{other_db_name}|{relevant_entity}')
                                case _:
                                    if return_tuple:
                                        return ()
                                    return None
                            if len(found_duplicates[-1]) == 1:
                                del found_duplicates[-1]
                            else:
                                found_duplicates[-1] = tuple(found_duplicates[-1])
                            for type_shorthand in type_checker.keys():
                                if current_db_name in type_checker[type_shorthand]:
                                    type_checker[type_shorthand].remove(current_db_name)
            for item in tuple(checked):
                if item.startswith(f"{current_db_name}|"):
                    checked.remove(item)

        try: del checked
        except NameError: pass
        try: del type_checker
        except NameError: pass
        try: del duplicate_match
        except NameError: pass
        try: del relevant_entities
        except NameError: pass
        try: del current_lines
        except NameError: pass
        try: del other_lines ; del other_line_count
        except NameError: pass
        try: del current_db_name
        except NameError: pass
        try: del other_db_name
        except NameError: pass
        try: del current_lines ; del current_line_count
        except NameError: pass
        try: del num_dbs
        except NameError: pass
        try: del line
        except NameError: pass
        try: del img_firstlines
        except NameError: pass

        alia_found_duplicates = []

        if include_other_entities:
            checked = set()
            found_extensions = {}
            for used_name in (aliaj := tuple([used_name for used_name in tuple(self.used_names) if '_alia_dosieroj.txt' in set(ZipFile(f'{self.db_path}/{used_name}.zip').namelist())])):
                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                    with zf.open('_alia_dosieroj.txt') as tf:
                        found_extensions[used_name] = {}
                        while True:
                            if not (entity := tf.readline()):
                                break
                            entity = decodeZipTxtLine(entity).split('|')[0]
                            if '.' in entity:
                                if (extension := entity[entity.rfind('.')+1:]) in found_extensions[used_name].keys():
                                    found_extensions[used_name][extension].append(entity)
                                else:
                                    found_extensions[used_name][extension] = [entity]
                            elif '|' in found_extensions[used_name].keys():
                                found_extensions[used_name]['|'].append(entity)
                            else:
                                found_extensions[used_name]['|'] = [entity]
                for extension in tuple(found_extensions[used_name].keys()):
                    found_extensions[used_name][extension] = tuple(found_extensions[used_name][extension])
            num_dbs = len(aliaj)
            for a in range(num_dbs):
                current_db_name = aliaj[a]
                current_alia_info = {}
                with ZipFile(f'{self.db_path}/{current_db_name}.zip') as zf:
                    with zf.open('_alia_dosieroj.txt') as tf:
                        while True:
                            if not (line := tf.readline()):
                                break
                            line = decodeZipTxtLine(line).split('|')
                            # modified date, size in bytes, md5 checksum
                            current_alia_info[line[0]] = (line[1],line[3],line[4])
                for extension in tuple(found_extensions[current_db_name].keys()):
                    if extension != '|':
                        num_items = len((items := tuple(found_extensions[current_db_name][extension])))
                        for b in range(num_items-1):
                            if f'{current_db_name}|{items[b]}' in checked:
                                continue
                            checked.add(f'{current_db_name}|{items[b]}')
                            now_item = current_alia_info[items[b]]
                            alia_found_duplicates.append([f'{current_db_name}|{items[b]}'])
                            for c in range(b+1,num_items):
                                if f'{current_db_name}|{items[c]}' in checked:
                                    continue
                                if now_item[0] == current_alia_info[items[c]][0]:
                                    if now_item[1] == current_alia_info[items[c]][1]:
                                        if now_item[2] == current_alia_info[items[c]][2]:
                                            alia_found_duplicates[-1].append(f'{current_db_name}|{items[c]}')
                                            checked.add(f'{current_db_name}|{items[c]}')
                            for c in range(a+1,num_dbs):
                                if extension in found_extensions[(other_db_name := aliaj[c])].keys():
                                    other_alia_info = {}
                                    with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf:
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                line = decodeZipTxtLine(line).split('|')
                                                if '.' in line[0] and not f'{other_db_name}|{line[0]}' in checked:
                                                    other_alia_info[line[0]] = (line[1],line[3],line[4])
                                    for other_item in tuple(other_alia_info.keys()):
                                        if now_item[0] == other_alia_info[other_item][0]:
                                            if now_item[1] == other_alia_info[other_item][1]:
                                                if now_item[2] == other_alia_info[other_item][2]:
                                                    alia_found_duplicates[-1].append(f'{other_db_name}|{other_item}')
                                                    checked.add(f'{other_db_name}|{other_item}')
                            if len(alia_found_duplicates[-1]) == 1:
                                del alia_found_duplicates[-1]
                            else:
                                alia_found_duplicates[-1] = tuple(alia_found_duplicates[-1])
                    else:
                        num_items = len((items := tuple(found_extensions[current_db_name][extension])))
                        for b in range(num_items-1):
                            if f'{current_db_name}|{items[b]}' in checked:
                                continue
                            checked.add(f'{current_db_name}|{items[b]}')
                            now_item = current_alia_info[items[b]]
                            alia_found_duplicates.append([f'{current_db_name}|{items[b]}'])
                            for c in range(b+1,num_items):
                                if f'{current_db_name}|{items[c]}' in checked:
                                    continue
                                if now_item[0] == current_alia_info[items[c]][0]:
                                    if now_item[1] == current_alia_info[items[c]][1]:
                                        if now_item[2] == current_alia_info[items[c]][2]:
                                            alia_found_duplicates[-1].append(f'{current_db_name}|{items[c]}')
                                            checked.add(f'{current_db_name}|{items[c]}')
                            for c in range(a+1,num_dbs):
                                if extension in found_extensions[(other_db_name := aliaj[c])].keys():
                                    other_alia_info = {}
                                    with ZipFile(f'{self.db_path}/{other_db_name}.zip') as zf:
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                line = decodeZipTxtLine(line).split('|')
                                                if not '.' in line[0] and not f'{other_db_name}|{line[0]}' in checked:
                                                    other_alia_info[line[0]] = (line[1],line[3],line[4])
                                    for other_item in tuple(other_alia_info.keys()):
                                        if now_item[0] == other_alia_info[other_item][0]:
                                            if now_item[1] == other_alia_info[other_item][1]:
                                                if now_item[2] == other_alia_info[other_item][2]:
                                                    alia_found_duplicates[-1].append(f'{other_db_name}|{other_item}')
                                                    checked.add(f'{other_db_name}|{other_item}')
                            if len(alia_found_duplicates[-1]) == 1:
                                del alia_found_duplicates[-1]
                            else:
                                alia_found_duplicates[-1] = tuple(alia_found_duplicates[-1])
                for item in tuple(checked):
                    if item.startswith(f"{current_db_name}|"):
                        checked.remove(item)
            try: del aliaj
            except NameError: pass
            for n in range(len(alia_found_duplicates)):
                alia_found_duplicates[n] = list(alia_found_duplicates[n])
                for x in range(len(alia_found_duplicates[n])):
                    alia_found_duplicates[n][x] = "%s\\%s" % (self.path_pointer[alia_found_duplicates[n][x][:alia_found_duplicates[n][x].find('|')]].replace('/','\\'),alia_found_duplicates[n][x][alia_found_duplicates[n][x].find('|')+1:])
                alia_found_duplicates[n] = tuple(alia_found_duplicates[n])

        if self.chloe_vocalization:
            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])

        if return_tuple or save_to_file:
            for n in range(len(found_duplicates)):
                found_duplicates[n] = list(found_duplicates[n])
                for x in range(len(found_duplicates[n])):
                    found_duplicates[n][x] = "%s\\%s.%s" % (self.path_pointer[found_duplicates[n][x][:found_duplicates[n][x].find("|")]].replace('/','\\'),found_duplicates[n][x][found_duplicates[n][x].find("|")+1:found_duplicates[n][x].rfind("_")],found_duplicates[n][x][found_duplicates[n][x].rfind("_")+1:])
                found_duplicates[n] = tuple(found_duplicates[n])

            if len((found_duplicates := tuple(found_duplicates + alia_found_duplicates))) and save_to_file:
                genDuplicateFinderResultFile(found_duplicates,output_file_type,output_location,output_name,csv_field_size_limit,csv_delimiter,overwriteOutput,set(self.image_types),force_file_generation,input_to_continue,grace_timer)
            if return_tuple:
                return found_duplicates

        return None


    def getTotalRefSize(self, check_type : str | tuple[str] | list[str] | set[str] = 'any', include_other_entities : bool = False, digi_info_unit : str = "bytes", relevant_decimals : int = 8, rounding : bool = False, return_integer : bool = False, terminal_progress_display : bool = False) -> int | float:
        '''
        Obtain he total size of actual referenced entities themselves.
        '''

        total_size = Decimal(0)

        if tqdm_imported:
            if terminal_progress_display:
                sys_clear()
            iterator = tqdm(tuple(self.used_names), disable = not terminal_progress_display, desc = "Getting Total Size of Actual Referenced")
        else:
            iterator = tuple(self.used_names)

        if isinstance(check_type,str):
            if (check_type := check_type.lower().strip()) == 'docx':
                check_type = 'doc'
            elif check_type in self.image_types:
                check_type = 'img'
            match check_type:
                case 'any' | 'all' | 'every':
                    if include_other_entities:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_alia_dosieroj.txt' in (items := tuple(zf.namelist())):
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (size := tf.readline()):
                                                break
                                            if (size := decodeZipTxtLine(size).split('|')[-1]) != '<NULL>':
                                                total_size += Decimal(size)
                                if '_metadata.txt' in (metadata_files :=  [item for item in items if not '/' in item and item.endswith('_metadata.txt')]):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).split('|')
                                            match line[1]:
                                                case 'TXT' | 'LOG' | 'BIN' | 'IMG' | 'SHP':
                                                    total_size += Decimal(line[-2])
                                                case _:
                                                    total_size += Decimal(line[-3])
                                    metadata_files.remove('_metadata.txt')
                                if len((metadata_files := tuple(metadata_files))):
                                    for metadata_file in metadata_files:
                                        with zf.open(metadata_file) as tf:
                                            line = tf.readline()
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                line = decodeZipTxtLine(line)
                                                total_size += Decimal(line[line.rfind('|')+1:])
                    else:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_metadata.txt' in (metadata_files :=  [item for item in tuple(zf.namelist()) if not '/' in item and item.endswith('_metadata.txt')]):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).split('|')
                                            match line[1]:
                                                case 'TXT' | 'LOG' | 'BIN' | 'IMG' | 'SHP':
                                                    total_size += Decimal(line[-2])
                                                case _:
                                                    total_size += Decimal(line[-3])
                                if len((metadata_files := tuple(metadata_files))):
                                    for metadata_file in metadata_files:
                                        with zf.open(metadata_file) as tf:
                                            line = tf.readline()
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                line = decodeZipTxtLine(line)
                                                total_size += Decimal(line[line.rfind('|')+1:])
                case 'txt' | 'log' | 'bin' | 'shp':
                    if include_other_entities:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_metadata.txt' in (items := set(zf.namelist())):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).lower().split('|')
                                            if check_type == line[1]:
                                                total_size += Decimal(line[-2])
                                if '_alia_dosieroj.txt' in items:
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).lower().split('|')
                                            if line[0].endswith(check_type):
                                                total_size += Decimal(line[-1])
                    else:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_metadata.txt' in (items := set(zf.namelist())):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).lower().split('|')
                                            if check_type == line[1]:
                                                total_size += Decimal(line[-2])
                case 'img':
                    if include_other_entities:
                        for used_name in iterator:
                            with Zipfile(f'{self.db_path}/{used_name}.zip') as tf:
                                if '_alia_dosieroj.txt' in (items := set(zf.namelist())):
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).split('|')
                                            if '.' in line[0]:
                                                if line[0][line[0].rfind('.')+1:] in self.known_image_types:
                                                    total_size += Decimal(line[-1])
                                if '_metadata.txt' in items:
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).lower().split('|')
                                            if line[1] == check_type:
                                                total_size += Decimal(line[-2])
                    else:
                        for used_name in iterator:
                            with Zipfile(f'{self.db_path}/{used_name}.zip') as tf:
                                if '_metadata.txt' in set(zf.namelist()):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).lower().split('|')
                                            if line[1] == check_type:
                                                total_size += Decimal(line[-2])
                case 'doc' | 'pdf':
                    if include_other_entities:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_metadata.txt' in (items := set(zf.namelist())):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).lower().split('|')
                                            if check_type == line[1]:
                                                total_size += Decimal(line[-3])
                                if '_alia_dosieroj.txt' in items:
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).lower().split('|')
                                            if line[0].endswith(check_type):
                                                total_size += Decimal(line[-1])
                    else:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_metadata.txt' in (items := set(zf.namelist())):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line).lower().split('|')
                                            if check_type == line[1]:
                                                total_size += Decimal(line[-3])
                case 'gdb':
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_metadata.txt' in (metadata_files := [item for item in tuple(zf.namelist()) if not '/' and item.endswith('_metadata.txt')]):
                                metadata_files.remove('_metadata.txt')
                            if len((metadata_files := tuple(metadata_files))):
                                for metadata_file in metadata_files:
                                    with zf.open(metadata_file) as tf:
                                        line = tf.readline()
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            line = decodeZipTxtLine(line)
                                            total_size += Decimal(line[line.rfind('|')+1:])
                case _:
                    if include_other_entities:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_alia_dosieroj.txt' in set(zf.namelist()):
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (size := tf.readline()):
                                                break
                                            if (size := decodeZipTxtLine(size).split('|')[-1]) != '<NULL>':
                                                total_size += Decimal(size)
                    else:
                        return 0
        elif isinstance(check_type,(tuple,list,set)):
            check_type = {item.lower().replace(' ','') for item in tuple(check_type)}
            for item in ('all','any','every'):
                if item in check_type:
                    check_type.remove(item)
            for item in self.image_types:
                if item in check_type:
                    check_type.remove(item)
                    check_type.add('img')
            if not len(check_type):
                return None
            if include_other_entities or 'alia' in check_type:
                if 'alia' in check_type:
                    check_type.remove('alia')
                if 'gdb' in check_type:
                    check_type.remove('gdb')
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_alia_dosieroj.txt' in (items := tuple(zf.namelist())):
                                with zf.open('_alia_dosieroj.txt') as tf:
                                    while True:
                                        if not (size := tf.readline()):
                                            break
                                        if (size := decodeZipTxtLine(size).split('|')[-1]) != '<NULL>':
                                            total_size += Decimal(size)
                            if '_metadata.txt' in (metadata_files := [item for item in items if not '/' in item and '_metadata.txt' in item]):
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = decodeZipTxtLine(line).lower().split('|')
                                        if line[1] in check_type:
                                            match line[1]:
                                                case 'txt' | 'bin' | 'img' | 'shp':
                                                    total_size += Decimal(line[-2])
                                                case _:
                                                    total_size += Decimal(line[-3])
                                metadata_files.remove('_metadata.txt')
                            for metadata_file in (metadata_files := tuple(metadata_files)):
                                with zf.open(metadata_file) as tf:
                                    line = tf.readline()
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = decodeZipTxtLine(line)
                                        total_size += Decimal(line[line.rfind('|')+1:])
                else:
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_alia_dosieroj.txt' in (items := tuple(zf.namelist())):
                                with zf.open('_alia_dosieroj.txt') as tf:
                                    while True:
                                        if not (size := tf.readline()):
                                            break
                                        if (size := decodeZipTxtLine(size).split('|')[-1]):
                                            total_size += Decimal(size)
                            if '_metadata.txt' in items:
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = decodeZipTxtLine(line).lower().split('|')
                                        if line[1] in check_type:
                                            match line[1]:
                                                case 'txt' | 'bin' | 'shp' | 'img':
                                                    total_size += Decimal(line[-2])
                                                case _:
                                                    total_size += Decimal(line[-3])
            else:
                if 'gdb' in check_type:
                    check_type.remove('gdb')
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_metadata.txt' in (metadata_files := [item for item in tuple(zf.namelist()) if not '/' in item and '_metadata.txt' in item]):
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = decodeZipTxtLine(line).lower().split('|')
                                        if line[1] == check_type:
                                            match line[1]:
                                                case 'txt' | 'bin' | 'shp' | 'img':
                                                    total_size += Decimal(line[-2])
                                                case _:
                                                    total_size += Decimal(line[-3])
                                metadata_files.remove('_metadata.txt')
                            for metadata_file in (metadata_files := tuple(metadata_files)):
                                with zf.open(metadata_file) as tf:
                                    line = tf.readline() # First line is redundant in this case.
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = decodeZipTxtLine(line)
                                        total_size += Decimal(line[line.rfind('|')+1:])
                else:
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_metadata.txt' in set(zf.namelist()):
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (line := tf.readline()):
                                            break
                                        line = decodeZipTxtLine(line).lower().split('|')
                                        if line[1] == check_type:
                                            match line[1]:
                                                case 'txt' | 'bin' | 'img' | 'shp':
                                                    total_size += Decimal(line[-2])
                                                case _:
                                                    total_size += Decimal(line[-3])
        else:
            # invalid input.
            return 0

        if self.chloe_vocalization:
            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])


        def totalRefSizeCal(num : Decimal, divisor : int, return_integer : bool, rounding : bool, relevant_decimals : int) -> int | float:
            if return_integer:
                return int(num / Decimal(divisor))
            elif rounding:
                return round(float(total_size / Decimal(divisor)),relevant_decimals)
            else:
                return float(total_size / Decimal(divisor))

        if len((digi_info_unit := digi_info_unit.strip())) > 3:
            digi_info_unit = digi_info_unit.lower()

        match digi_info_unit:
            case 'kilobyte' | 'kilobytes' | 'kB' | 'KB':
                return totalRefSizeCal(total_size,1000,return_integer,rounding,relevant_decimals)
            case 'kibibyte' | 'kibibytes' | 'KiB':
                return totalRefSizeCal(total_size,1024,return_integer,rounding,relevant_decimals)
            case 'megabyte' | 'megabytes' | 'MB':
                return totalRefSizeCal(total_size,1_000_000,return_integer,rounding,relevant_decimals)
            case 'mebibyte' | 'mebibytes' | 'MiB':
                return totalRefSizeCal(total_size,1_048_576,return_integer,rounding,relevant_decimals)
            case 'gigabyte' | 'gigabytes' | 'GB':
                return totalRefSizeCal(total_size,1_000_000_000,return_integer,rounding,relevant_decimals)
            case 'gibibyte' | 'gibibytes' | 'GiB':
                return totalRefSizeCal(total_size,1_073_741_824,return_integer,rounding,relevant_decimals)
            case 'terabyte' | 'terabytes' | 'TB':
                return totalRefSizeCal(total_size,1_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'tebibyte' | 'tebibytes' | 'TiB':
                return totalRefSizeCal(total_size,1_099_511_627_776,return_integer,rounding,relevant_decimals)
            case 'petabyte' | 'petabytes' | 'PB':
                return totalRefSizeCal(total_size,1_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'pebibyte' | 'pebibytes' | 'PiB':
                return totalRefSizeCal(total_size,1_125_899_906_842_624,return_integer,rounding,relevant_decimals)
            case 'exabyte' | 'exabytes' | 'EB':
                return totalRefSizeCal(total_size,1_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'exbibyte' | 'exbibytes' | 'EiB':
                return totalRefSizeCal(total_size,1_152_921_504_606_846_976,return_integer,rounding,relevant_decimals)
            case 'zettabyte' | 'zettabytes' | 'ZB':
                return totalRefSizeCal(total_size,1_000_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'zebibyte' | 'zebibytes' | 'ZiB':
                return totalRefSizeCal(total_size,1_180_591_620_717_411_303_424,return_integer,rounding,relevant_decimals)
            case 'yottabyte' | 'yottabytes' | 'YB':
                return totalRefSizeCal(total_size,1_000_000_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'yobibyte' | 'yobibytes' | 'YiB':
                return totalRefSizeCal(total_size,1_208_925_819_614_629_174_706_176,return_integer,rounding,relevant_decimals)
            case 'ronnabyte' | 'ronnabytes' | 'RB':
                return totalRefSizeCal(total_size,1_000_000_000_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'robibyte' | 'robibytes' | 'RiB':
                return totalRefSizeCal(total_size,1_237_940_039_285_380_274_899_124_224,return_integer,rounding,relevant_decimals)
            case 'quettabyte' | 'quettabytes' | 'QB':
                return totalRefSizeCal(total_size,1_000_000_000_000_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'quebibyte' | 'quebibytes' | 'qubibyte' | 'qubibytes' | 'QiB':
                return totalRefSizeCal(total_size,1_267_650_600_228_229_401_496_703_205_376,return_integer,rounding,relevant_decimals)
            case 'bit' | 'bits' | 'b':
                if return_integer:
                    return int(num * Decimal(8))
                elif rounding:
                    return round(float(total_size * Decimal(8)),relevant_decimals)
                else:
                    return float(total_size * Decimal(8))
            case 'kilobit' | 'kilobits' | 'kb' | 'Kb':
                return totalRefSizeCal(total_size,125,return_integer,rounding,relevant_decimals)
            case 'kibibit' | 'kibibits' | 'Kib':
                return totalRefSizeCal(total_size,128,return_integer,rounding,relevant_decimals)
            case 'megabit' | 'megabits' | 'Mb':
                return totalRefSizeCal(total_size,125_000,return_integer,rounding,relevant_decimals)
            case 'mebibit' | 'mebibits' | 'Mib':
                return totalRefSizeCal(total_size,131_072,return_integer,rounding,relevant_decimals)
            case 'gigabit' | 'gigabits' | 'Gb':
                return totalRefSizeCal(total_size,125_000_000,return_integer,rounding,relevant_decimals)
            case 'gibibit' | 'gibibits' | 'Gib':
                return totalRefSizeCal(total_size,134_217_728,return_integer,rounding,relevant_decimals)
            case 'terabit' | 'terabits' | 'Tb':
                return totalRefSizeCal(total_size,125_000_000_000,return_integer,rounding,relevant_decimals)
            case 'tebibit' | 'tebibits' | 'Tib':
                return totalRefSizeCal(total_size,137_438_953_472,return_integer,rounding,relevant_decimals)
            case 'petabit' | 'petabits' | 'Pb':
                return totalRefSizeCal(total_size,125_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'pebibit' | 'pebibits' | 'Pib':
                return totalRefSizeCal(total_size,140_737_488_355_328,return_integer,rounding,relevant_decimals)
            case 'exabit' | 'exabits' | 'Eb':
                return totalRefSizeCal(total_size,125_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'exbibit' | 'exbibits' | 'Eib':
                return totalRefSizeCal(total_size,144_115_188_075_855_872,return_integer,rounding,relevant_decimals)
            case 'zettabit' | 'zettabits' | 'Zb':
                return totalRefSizeCal(total_size,125_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'zebibit' | 'zebibits' | 'Zib':
                return totalRefSizeCal(total_size,147_573_952_589_676_412_928,return_integer,rounding,relevant_decimals)
            case 'yottabit' | 'yottabits' | 'Yb':
                return totalRefSizeCal(total_size,125_000_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'yobibit' | 'yobibits' | 'Yib':
                return totalRefSizeCal(total_size,151_115_727_451_828_646_838_272,return_integer,rounding,relevant_decimals)
            case 'ronnabit' | 'ronnabits' | 'Rb':
                return totalRefSizeCal(total_size,125_000_000_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'robibit' | 'robibits' | 'Rib':
                return totalRefSizeCal(total_size,154_742_504_910_672_534_362_390_528,return_integer,rounding,relevant_decimals)
            case 'quettabit' | 'quettabits' | 'Qb':
                return totalRefSizeCal(total_size,125_000_000_000_000_000_000_000_000_000,return_integer,rounding,relevant_decimals)
            case 'quebibit' | 'qubibit' | 'quebibits' | 'qubibits' | 'Qib':
                return totalRefSizeCal(total_size,158_456_325_028_528_675_187_087_900_672,return_integer,rounding,relevant_decimals)
            case _:
                # bytes
                if return_integer:
                    return int(total_size)
                elif rounding:
                    return round(float(total_size),relevant_decimals)
                else:
                    return float(total_size)


    def getTotalRefNum(self, check_type : str | tuple[str] | list[str] | set[str] = 'any', size_query : str | None = None, include_other_entities : bool = False, terminal_progress_display : bool = False) -> int:
        '''
        Obtain the number of entities in database.
        '''

        entity_counter = 0

        if tqdm_imported:
            if terminal_progress_display:
                sys_clear()
            iterator = tqdm(tuple(self.used_names), disable = not terminal_progress_display, desc = "Counting Referenced Entities")
        else:
            iterator = tuple(self.used_names)

        valid_size_query_input = False
        if size_query is None:
            size_tester = None
        else:
            if (size_tester := getSizeQueryTuple(size_query)) is None:
                size_tester = None
            else:
                valid_size_query_input = True

        if isinstance(check_type,str):
            if valid_size_query_input:
                match (check_type := check_type.lower().strip()):
                    case 'all' | 'any' | 'every':
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := {item for item in tuple(zf.namelist()) if not '/' in item and item.endswith("_metadata.txt")}):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (num := tf.readline()):
                                                    break
                                                num = int(decodeZipTxtLine(num).split('|')[4])
                                                if any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                                        items.remove('_metadata.txt')
                                    if len((items := tuple(items))):
                                        for item in items:
                                            if item.lower().endswith("_gdb_metadata.txt"):
                                                entity_counter += 1
                                    del items
                                    if '_alia_dosieroj.txt' in set(zf.namelist()):
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (num := tf.readline()):
                                                    break
                                                num = int(decodeZipTxtLine(num).split('|')[4])
                                                if any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                        else:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := {item for item in tuple(zf.namelist()) if not '/' in item and item.endswith("_metadata.txt")}):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (num := tf.readline()):
                                                    break
                                                num = int(decodeZipTxtLine(num).split('|')[4])
                                                if any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                                        items.remove('_metadata.txt')
                                    if len((items := tuple(items))):
                                        for item in items:
                                            if item.lower().endswith("_gdb_metadata.txt"):
                                                entity_counter += 1
                    case 'txt' | 'log' | 'bin' | 'shp' | 'pdf':
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := set(zf.namelist())):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')
                                                num = int(entity[4])
                                                if entity[0].endswith(f'_{check_type}') and any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                                    if '_alia_dosieroj.txt' in items:
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')
                                                num = int(entity[4])
                                                if entity[0].endswith(f'.{check_type}') and any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                        else:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in set(zf.namelist()):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')
                                                num = int(entity[4])
                                                if entity[0].endswith(f'_{check_type}') and any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                    case 'doc':
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := set(zf.namelist())):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')
                                                num = int(entity[4])
                                                if entity[0].endswith('_docx') and any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                                    if '_alia_dosieroj.txt' in items:
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')
                                                num = int(entity[4])
                                                if entity.endswith('.docx') and any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                        else:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in set(zf.namelist()):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity.endswith('_docx'):
                                                    entity_counter += 1
                    case 'img':
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := set(zf.namelist())):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')
                                                num = int(entity[4])
                                                if entity[0][entity[0].rfind('_')+1:] in self.image_types and any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                                    if '_alia_dosieroj.txt' in items:
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')
                                                num = int(entity[4])
                                                if entity[0][entity[0].rfind('.')+1:] in self.image_types and any([test.range_check(num) for test in size_tester]):
                                                    entity_counter += 1
                        else:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in set(zf.namelist()):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity[entity.rfind('_')+1:] in self.image_types:
                                                    entity_counter += 1
                    case 'gdb':
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                entity_counter += len([item for item in tuple(zf.namelist()) if not '/' in item and item.lower().endswith('_gdb_metadata.txt')])
                    case 'alia':
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_alia_dosieroj.txt' in set(zf.namelist()):
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        if not (num := tf.readline()):
                                            break
                                        num = int(decodeZipTxtLine(num).split('|')[4])
                                        if any([test.range_check(num) for test in size_tester]):
                                            entity_counter += 1
                    case _:
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_alia_dosieroj.txt' in set(zf.namelist()):
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            if not (num := tf.readline()):
                                                break
                                            num = int(decodeZipTxtLine(num).split('|')[4])
                                            if any([test.range_check(num) for test in size_tester]):
                                                entity_counter += 1
                        else:
                            return 0
            else:
                match (check_type := check_type.lower().strip()):
                    case 'all' | 'any' | 'every':
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := {item for item in tuple(zf.namelist()) if not '/' in item and item.endswith("_metadata.txt")}):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                entity_counter += 1
                                        items.remove('_metadata.txt')
                                    if len((items := tuple(items))):
                                        for item in items:
                                            if item.lower().endswith("_gdb_metadata.txt"):
                                                entity_counter += 1
                                    del items
                                    if '_alia_dosieroj.txt' in set(zf.namelist()):
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                entity_counter += 1
                        else:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := {item for item in tuple(zf.namelist()) if not '/' in item and item.endswith("_metadata.txt")}):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (line := tf.readline()):
                                                    break
                                                entity_counter += 1
                                        items.remove('_metadata.txt')
                                    if len((items := tuple(items))):
                                        for item in items:
                                            if item.lower().endswith("_gdb_metadata.txt"):
                                                entity_counter += 1
                    case 'txt' | 'log' | 'bin' | 'shp' | 'pdf':
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := set(zf.namelist())):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity.endswith(f'_{check_type}'):
                                                    entity_counter += 1
                                    if '_alia_dosieroj.txt' in items:
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity.endswith(f'.{check_type}'):
                                                    entity_counter += 1
                        else:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in set(zf.namelist()):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity.endswith(f'_{check_type}'):
                                                    entity_counter += 1
                    case 'doc':
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := set(zf.namelist())):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity.endswith('_docx'):
                                                    entity_counter += 1
                                    if '_alia_dosieroj.txt' in items:
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity.endswith('.docx'):
                                                    entity_counter += 1
                        else:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in set(zf.namelist()):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity.endswith('_docx'):
                                                    entity_counter += 1
                    case 'img':
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in (items := set(zf.namelist())):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity[entity.rfind('_')+1:] in self.image_types:
                                                    entity_counter += 1
                                    if '_alia_dosieroj.txt' in items:
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity[entity.rfind('.')+1:] in self.image_types:
                                                    entity_counter += 1
                        else:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_metadata.txt' in set(zf.namelist()):
                                        with zf.open('_metadata.txt') as tf:
                                            while True:
                                                if not (entity := tf.readline()):
                                                    break
                                                entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                                if entity[entity.rfind('_')+1:] in self.image_types:
                                                    entity_counter += 1
                    case 'gdb':
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                entity_counter += len([item for item in tuple(zf.namelist()) if not '/' in item and item.lower().endswith('_gdb_metadata.txt')])
                    case 'alia':
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_alia_dosieroj.txt' in set(zf.namelist()):
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        if not (line := tf.readline()):
                                            break
                                        entity_counter += 1
                    case _:
                        if include_other_entities:
                            for used_name in iterator:
                                with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                    if '_alia_dosieroj.txt' in set(zf.namelist()):
                                        with zf.open('_alia_dosieroj.txt') as tf:
                                            if not (line := tf.readline()):
                                                break
                                            entity_counter += 1
                        else:
                            return 0
        elif isinstance(check_type,(list,tuple,set)):
            check_type = list(check_type)
            for n in range(len(check_type)):
                check_type[n] = check_type[n].lower().strip()
            for item in ('all','any','every'):
                if item in check_type:
                    check_type.remove(item)
            if 'img' in check_type:
                check_type.remove('img')
                for image_type in self.image_types:
                    check_type.append(image_type)
            if 'doc' in check_type:
                check_type.remove('doc')
                check_type.append('docx')
            alia_enabled = False
            if 'alia' in check_type:
                check_type.remove('alia')
                alia_enabled = True
            elif include_other_entities:
                alia_enabled = True
            if not len(check_type):
                return None
            check_type = set(check_type)
            if valid_size_query_input:
                if alia_enabled:
                    if len(check_type):
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_metadata.txt' in (items := {thing for thing in tuple(zf.namelist()) if not '/' in thing}):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = decodeZipTxtLine(entity).lower().split('|')
                                            num = int(entity[4])
                                            if entity[0][entity[0].rfind('_')+1:] in check_type and any([test.range_check(num) for test in size_tester]):
                                                entity_counter += 1
                                if '_alia_dosieroj.txt' in items:
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = decodeZipTxtLine(entity).lower().split('|')
                                            num = int(entity[4])
                                            if entity[0][entity[0].rfind('.')+1:] in check_type and any([test.range_check(num) for test in size_tester]):
                                                entity_counter += 1
                                for thing in tuple(items):
                                    if thing.lower().endswith('_gdb_metadata.txt'):
                                        entity_counter += 1
                    else:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_alia_dosieroj.txt' in set(zf.namelist()):
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (num := tf.readline()):
                                                break
                                            num = int(decodeZipTxtLine(num).split('|')[4])
                                            if any([test.range_check(num) for test in size_tester]):
                                                entity_counter += 1
                else:
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_metadata.txt' in (items := {thing for thing in tuple(zf.namelist()) if not '/' in thing}):
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (entity := tf.readline()):
                                            break
                                        entity = decodeZipTxtLine(entity).lower().split('|')
                                        num = int(entity[4])
                                        if entity[0][entity[0].rfind('_')+1:] in check_type and any([test.range_check(num) for test in size_tester]):
                                            entity_counter += 1
                            for thing in tuple(items):
                                if thing.lower().endswith('_gdb_metadata.txt'):
                                    entity_counter += 1
            else:
                if alia_enabled:
                    if len(check_type):
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_metadata.txt' in (items := {thing for thing in tuple(zf.namelist()) if not '/' in thing}):
                                    with zf.open('_metadata.txt') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                            if entity[entity.rfind('_')+1:] in check_type:
                                                entity_counter += 1
                                if '_alia_dosieroj.txt' in items:
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (entity := tf.readline()):
                                                break
                                            entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                            if entity[entity.rfind('.')+1:] in check_type:
                                                entity_counter += 1
                                for thing in tuple(items):
                                    if thing.lower().endswith('_gdb_metadata.txt'):
                                        entity_counter += 1
                    else:
                        for used_name in iterator:
                            with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                                if '_alia_dosieroj.txt' in set(zf.namelist()):
                                    with zf.open('_alia_dosieroj.txt') as tf:
                                        while True:
                                            if not (line := tf.readline()):
                                                break
                                            entity_counter += 1
                else:
                    for used_name in iterator:
                        with ZipFile(f'{self.db_path}/{used_name}.zip') as zf:
                            if '_metadata.txt' in (items := {thing for thing in tuple(zf.namelist()) if not '/' in thing}):
                                with zf.open('_metadata.txt') as tf:
                                    while True:
                                        if not (entity := tf.readline()):
                                            break
                                        entity = decodeZipTxtLine(entity).lower().split('|')[0]
                                        if entity[entity.rfind('_')+1:] in check_type:
                                            entity_counter += 1
                            for thing in tuple(items):
                                if thing.lower().endswith('_gdb_metadata.txt'):
                                    entity_counter += 1
        else:
            return 0

        if self.chloe_vocalization:
            playChloeHappy(self.wakeup_buffer[0],self.wakeup_buffer[1])

        return entity_counter


    def getAllAliaExtensions(self) -> None:

        alia_extensions = set()

        for db_name in tuple(self.used_names):
            with ZipFile(f'{self.db_path}/{db_name}.zip') as zf:
                if '_alia_dosieroj.txt' in set(zf.namelist()):
                    with zf.open('_alia_dosieroj.txt') as tf:
                        while True:
                            if not (line := tf.readline()):
                                break
                            line = decodeZipTxtLine(line).split('|')[0]
                            if '.' in line:
                                alia_extensions.add(line[line.rfind('.')+1:])

        alia_extensions = tuple(sorted(alia_extensions))

        with open('C:/Users/AJL/Documents/alia_extensions.txt','w',encoding='utf-8') as tf:
            tf.write(alia_extensions[0])
            for n in range(1,len(alia_extensions)):
                tf.write(f'\n{alia_extensions[n]}')

        return None
