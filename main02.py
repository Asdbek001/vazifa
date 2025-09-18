#1.Uchta sonni qabul qilib, ularning o‘rtachasini hisoblovchi funksiya yozing.
#2.Berilgan matnni teskari tartibda qaytaruvchi funksiya yozing (def reverse_text(text: str) -> str).
#3.Ro‘yxatda eng katta sonni topuvchi funksiya yozing. 
#4.Foydalanuvchidan ism va yosh so‘rab, xabar qaytaruvchi funksiya yozing.
#5.Son juft yoki toq ekanligini tekshiruvchi funksiya yozing (def is_even(n: int) -> bool).
#1
def son_ortacha(a, b, c):
    return (a + b + c) / 3
javob = son_ortacha(3, 6, 9)
#2
def matn(matn):
    return matn[::-1]
#3
def eng_katta(sonlar):
    return max(sonlar)
sonlar = [1,2,3,4,5,6,7,8,9]
print(eng_katta(sonlar))
#4
def eng_katta(sonlar):
    return sonlar
sonlar = input("Ismingizni kiriting: ")
sonlar2 = input("Yoshingizni kiriting: ")
print(f"Salom {sonlar}. Siz {sonlar2} yoshdasiz.")
#5
def juft_toq(n: int) -> bool:
    return n % 2 == 0
print(juft_toq(4))
print(juft_toq(5))
