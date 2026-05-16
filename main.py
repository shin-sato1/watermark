# やること
# 画像に透かしを入れる tkinterを使って行う

# tkinterを使う
# 1	画像を入れる機能
# 2	テキストやロゴを画像に入れる機能
# 3	テキストやロゴを消す機能
# 4	テキストやロゴをマウスで動かせる機能

# 追加
# 1	画像を表示させる

# 疑問
# テキストやロゴをどうやって透かして表示するか


# テキスト
# 1	文字の内容を変更できるようにする
# 2	テキストで変更したら画像に表示してあるテキストも変更しているように

from tkinter import *
from tkinter import filedialog
from PIL import ImageTk,Image,ImageDraw,ImageFont



window = Tk()
window.geometry('500x700')

# -------------------------------------------------------------------------------
# やること再整理
# 画面を2つ用意する
# 1つは画像、ロゴ、文字を表示させる

# 2つ目は編集するところ
# 2つ目のuiを具体的にいうと、画像を入れるところ、文字を入れる、文字の大きさを変える、文字の透明度を変える、文字の場所をb1 motionを使って変更する。
# 同様にロゴも入れられるようにする。ロゴは画像と同様にpcから探せるようにする。ロゴは画像の大きさの1/10で表示させる。

# #画面を二つ
# image_window = Toplevel(window)
# image_window.title('image_window')


# image_label = Label(image_window)
# image_label.pack()


#編集用のuiを作る
label = Label(window,text='透かしを入れる画像')
label.pack()


text_items = []
logo_items = []

select_item = None

#画像を表示
def resized_img_function(img,width_size,height_size):
    '''画像の大きさを整える'''
    width,height = img.size

    max_width = width_size
    max_height= height_size

    ratio = min(max_width / width , max_height / height)
    new_width = int(width*ratio)
    new_height = int(height*ratio)

    resized_img = img.resize((new_width,new_height),Image.Resampling.LANCZOS)
    return resized_img


#元画像
tk_img = None
#テキストとロゴを入れるところ
overlay_img = None
#合成する　表示用の役割
display_img = None
#originalの画像の大きさを決める
resize_height = 500
resize_width = 500
def open_image():
    global resized_img
    global image_label
    global original_img_height
    global original_img_width
    file_path = filedialog.askopenfilename()

    if file_path == '':
        return
    
    #convert('RGBA')入れる理由。合成するときに同じRGBAじゃないとできないから
    img = Image.open(file_path).convert('RGBA')
    original_img_height,original_img_width = img.size
    resized_img = resized_img_function(img,resize_height,resize_width)

    #画面を二つ
    image_window = Toplevel(window)
    image_window.title('image_window')
    image_label = Label(image_window)
    image_label.pack()

    #291から移した
    image_label.bind('<Button-1>',select_item)
    image_label.bind('<B1-Motion>',drag_item)

    composite()



button = Button(window, text="画像を選択", command=open_image,width=10)
button.pack()

save_target_image = None
#合成用funcition
def composite():
    #なぜresized_imgでtk_imgじゃないのか疑問
    global overlay_img
    global save_target_image

    #overlayをリセットする
    overlay_img = Image.new(
        'RGBA',
        resized_img.size,
        (0,0,0,0)
    )

    #テキストの挿入
    draw = ImageDraw.Draw(overlay_img)
    for item in text_items:
        font = ImageFont.truetype(
            "/System/Library/Fonts/ヒラギノ角ゴシック W4.ttc",
            item['font_size'],
        )

        draw.text(
            #座標
            (item['x'],item['y']),
            item['text'],
            fill=(255,0,0,item['alpha']),
            font=font
        )

    #ロゴの挿入
    for item in logo_items:
        
        overlay_img.paste(
            item['image'],
            (item['x'],item['y']),
            item['image'],
        )

    #合成
    display_img = resized_img.copy()

    #合成
    display_img.alpha_composite(
        overlay_img,
    )
    save_target_image = display_img
    tk_img = ImageTk.PhotoImage(display_img)
    image_label.config(image=tk_img)
    image_label.image = tk_img


#透かし文字
label_text = Label(window,text='透かし文字を入れてください')
label_text.pack()

entry_text = Entry(window)
entry_text.pack()


#テキストサイズをスケールを使って変える
label_font = Label(window,text='文字のサイズを調整',)
label_font.pack()

scale_font = Scale(
    window,
    from_ = 20,
    to = 100,
    orient = HORIZONTAL,
)
scale_font.set(50)
scale_font.pack()


#透明度をスケールを使って変える
label_alpha = Label(window,text='文字の透明度を調整')
label_alpha.pack()

scale_alpha = Scale(
    window,
    from_=0,
    to=255,
    orient=HORIZONTAL,
)

scale_alpha.set(100)
scale_alpha.pack()


def watermark_insert_text():
    '''文字をtext_itemsに入れる'''
    text = entry_text.get()
    if text == '':
        return

    text_items.append({
        'text': text,
        'x':0,
        'y':0,
        'alpha': scale_alpha.get(), 
        'font_size': scale_font.get(),
    })
    composite()


button_text = Button(window,text='テキスト入力',command=watermark_insert_text)
button_text.pack()


#logoを入れられるようにする
def watermark_insert_logo():
    '''ロゴをoverlayに入れる'''
    file_path = filedialog.askopenfilename()

    if file_path == '':
        return
    
    img = Image.open(file_path).convert('RGBA')
    #ここをいじれば画像の透明度を変えられる気がする
    # img = img.putalpha(scale_image_transparency.get())
    #ここをいじれば挿入する画像の大きさを変更できる気がする
    logo_img = resized_img_function(img,scale_image_size.get(),scale_image_size.get())
    logo_img.putalpha(scale_image_transparency.get())

    logo_items.append({
        'image': logo_img,
        'x': 100,
        'y': 100,
    })
    composite()


#画像の大きさを調整するスケール
label_image_size = Label(window,text='画像の大きさを調整')
label_image_size.pack()

scale_image_size = Scale(
    window,
    from_ = 100,
    to = 600,
    orient = HORIZONTAL,
)
scale_image_size.set(400)
scale_image_size.pack()


#画像の透明度を調整するスケール
label_transparency = Label(window,text='画像の透明度を調整')
label_transparency.pack()

scale_image_transparency = Scale(
    window,
    from_ = 0,
    to = 255,
    orient = HORIZONTAL,
)
scale_image_transparency.set(100)
scale_image_transparency.pack()


label_logo = Label(window,text='透かしロゴを入れてください')
label_logo.pack()

button_overay = Button(window, text="画像を選択", command=watermark_insert_logo,width=10)
button_overay.pack()

#マウスで動かすものを選択する
def select_item(event):
    global selected_item

    if len(text_items) > 0:
        selected_item = text_items[-1]

    if len(logo_items) > 0:
        selected_item = logo_items[-1]


def drag_item(event):
    if select_item is None:
        return
    
    selected_item['x'] = event.x
    selected_item['y'] = event.y
    composite()


#リセット
def reset():
    global text_items
    global logo_items

    text_items = []
    logo_items = []

    #1個消す できない　index out of range
    # del text_items[0]
    # del logo_items[0]

    composite()

button_reset = Button(window,text='リセットする',command=reset)
button_reset.pack()



num = 0
#画像を元の大きさに戻してパソコンに保存する
def save_image():
    global num
    num += 1
    if save_target_image is None:
        print('何も入っていない')
        return
    
    print(save_target_image.size)
    save_target_image_1 = save_target_image.resize((original_img_height,original_img_width))
    save_target_image_1.save(f'test_{num}.png')
    print(save_target_image_1.size)
    print('保存')

label_save = Label(window,text='画像を保存する')
label_save.pack()

button_save = Button(window,text='保存',command=save_image)
button_save.pack()


window.mainloop()
