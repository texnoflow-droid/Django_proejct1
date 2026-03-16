from django.http import HttpResponse

def student_list(request):
    # Ko'p qatorli HTML uchun uchta qo'shtirnoq ishlatamiz
    html_content = """
    <!DOCTYPE html>
    <html lang="uz">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Maktab O'qituvchilari Albomi</title>
        <style>
            /* CSS-ni ham shu yerga yozib ketish xatolarni kamaytiradi */
            body { margin: 0; font-family: sans-serif; background: #111; color: white; }
            .album-container { padding: 20px; text-align: center; }
            .teachers-grid { 
                display: grid; 
                grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); 
                gap: 20px; 
                padding: 20px; 
            }
            .card { background: rgba(255,255,255,0.1); padding: 10px; border-radius: 10px; }
            .card img { width: 100%; border-radius: 5px; }
            .gold-line { border: 1px solid gold; margin: 20px 0; }
        </style>
    </head>
    <body>
        <div class="album-container">
            <h1>MAKTAB O'QITUVCHILARI</h1>
            <p class="year-badge">2024-2025 o'quv yili</p>

            <div class="top-section" style="display: flex; justify-content: space-around; flex-wrap: wrap;">
                <div class="card">
                    <img src="https://via.placeholder.com/150" alt="Direktor">
                    <h3>Direktor</h3>
                </div>
                <div class="card">
                    <img src="https://via.placeholder.com/150" alt="Sinf rahbari">
                    <h3>Sinf rahbari</h3>
                </div>
            </div>

            <hr class="gold-line">

            <div class="teachers-grid">
                <div class="card"><p>Aliyev Aziz</p></div>
                <div class="card"><p>Karimova Dilnoza</p></div>
                <div class="card"><p>Ismoilov Bekzod</p></div>
                </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html_content)

def student_info(request):
    return HttpResponse("<h1 style='color: red; background-color: yellow; border-radius: 10px; padding: 10px;'>O'quvchi haqida batafsil ma'lumot</h1>")