import ctypes,sys
from samples import *; from data import *; from rules import *
sys.path.insert(0,'lib')
import espeakng_loader as E
lib=ctypes.CDLL(E.get_library_path())
lib.espeak_Initialize(2,0,E.get_data_path().encode(),0)
assert lib.espeak_SetVoiceByName(b'en-us')==0
lib.espeak_TextToPhonemes.restype=ctypes.c_char_p
lib.espeak_TextToPhonemes.argtypes=[ctypes.POINTER(ctypes.c_char_p),ctypes.c_int,ctypes.c_int]
def say1(w):
    p=ctypes.c_char_p(w.encode()); return lib.espeak_TextToPhonemes(ctypes.byref(p),1,2).decode()
def say(ws): return [say1(w) for w in ws]
if __name__=='__main__':
    for L,ws in list(SAMPLES.items())+[('att','kar khar Nothkhar Nothkar drenkhar gankar vhen sevh vurn korth Marthar dekh sekh vael'.split())]:
        print(L,' '.join(f'{a}={b}' for a,b in zip(ws,say(ws))))
