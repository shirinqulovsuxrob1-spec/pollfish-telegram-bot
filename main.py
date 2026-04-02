<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BOSS KABOB HISOBOTI</title>
    <style>
        :root {
            --bg-dark: #0b1120;
            --card-dark: #172033;
            --accent: #f59e0b; 
            --text-white: #f8fafc;
            --border: #1e293b;
            --success: #10b981;
            --danger: #ef4444;
        }

        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-dark);
            color: var(--text-white);
            margin: 0;
            padding: 20px;
        }

        .container { max-width: 1200px; margin: auto; }

        .navbar {
            display: flex;
            gap: 10px;
            padding-bottom: 20px;
            justify-content: center;
            border-bottom: 1px solid var(--border);
            margin-bottom: 30px;
        }

        .nav-btn {
            background: #1e293b;
            color: var(--text-white);
            border: 1px solid var(--border);
            padding: 10px 25px;
            border-radius: 10px;
            cursor: pointer;
            font-weight: bold;
            font-size: 14px;
            text-transform: uppercase;
            transition: 0.3s;
        }

        .nav-btn.active {
            background-color: var(--accent);
            color: #000;
            border-color: var(--accent);
        }

        .tab-content { display: none; }
        .tab-content.active { display: block; animation: fadeIn 0.3s; }

        @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }

        .card {
            background: var(--card-dark);
            border-radius: 16px;
            padding: 25px;
            border: 1px solid var(--border);
            margin-bottom: 20px;
        }

        .form-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
            gap: 10px;
            margin-bottom: 15px;
        }

        input, select {
            background: #0f172a;
            border: 1px solid var(--border);
            color: white;
            padding: 12px;
            border-radius: 8px;
            outline: none;
        }

        .btn-action {
            background: var(--accent);
            color: #000;
            border: none;
            padding: 12px;
            border-radius: 8px;
            font-weight: bold;
            cursor: pointer;
        }

        table { width: 100%; border-collapse: collapse; }
        th, td { text-align: left; padding: 15px; border-bottom: 1px solid var(--border); }
        th { color: #94a3b8; font-size: 12px; }

        .stat-card {
            background: #1e293b;
            padding: 20px;
            border-radius: 15px;
            border-left: 5px solid var(--accent);
            margin-bottom: 15px;
        }

        /* --- MUVAFFAQIYATLI SAQLANDI BILDIRISHNOMASI --- */
        #toast {
            position: fixed;
            top: 20px;
            right: 20px;
            background: var(--success);
            color: white;
            padding: 15px 25px;
            border-radius: 10px;
            font-weight: bold;
            display: none;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            z-index: 1000;
            animation: slideIn 0.5s ease-out;
        }

        @keyframes slideIn {
            from { transform: translateX(100%); opacity: 0; }
            to { transform: translateX(0); opacity: 1; }
        }

        #loader {
            text-align: center;
            padding: 10px;
            color: var(--accent);
            font-weight: bold;
            font-style: italic;
        }
    </style>
</head>
<body>

<div id="toast">✅ Muvaffaqiyatli saqlandi!</div>

<div class="container">
    <h1 style="text-align: center; color: var(--accent);">👑 BOSS KABOB</h1>

    <div class="navbar">
        <button class="nav-btn active" onclick="switchTab(event, 'ombor-tab')">OMBORXONA</button>
        <button class="nav-btn" onclick="switchTab(event, 'savdo-tab')">SAVDO</button>
        <button class="nav-btn" onclick="switchTab(event, 'hisobot-tab')">HISOBOT</button>
    </div>

    <div id="loader" style="visibility: hidden;">⏳ Ishlanmoqda...</div>

    <div id="ombor-tab" class="tab-content active">
        <div class="card">
            <div class="form-grid">
                <input type="text" id="in-name" placeholder="Mahsulot nomi">
                <input type="number" id="in-qty" placeholder="Miqdori">
                <select id="in-unit"><option value="kg">kg</option><option value="dona">dona</option></select>
                <input type="number" id="in-price" placeholder="Narxi">
                <button class="btn-action" onclick="addStock()">Qo'shish</button>
            </div>
        </div>
        <div class="card">
            <table>
                <thead><tr><th>Mahsulot</th><th>Qoldiq</th><th>Birlik</th><th>Narxi</th><th>Jami</th></tr></thead>
                <tbody id="stock-list"></tbody>
            </table>
        </div>
    </div>

    <div id="savdo-tab" class="tab-content">
        <div class="card">
            <div class="form-grid">
                <select id="sale-name-select"></select>
                <input type="number" id="sale-qty" placeholder="Sotuv soni/kg">
                <input type="number" id="sale-price" placeholder="Sotish narxi">
                <button class="btn-action" onclick="makeSale()" style="background:var(--success); color:white;">Sotish</button>
            </div>
        </div>
        <div class="card">
            <table>
                <thead><tr><th>Vaqt</th><th>Mahsulot</th><th>Summa</th><th>Foyda</th></tr></thead>
                <tbody id="sales-list"></tbody>
            </table>
        </div>
    </div>

    <div id="hisobot-tab" class="tab-content">
        <div class="stat-card"><h4>Bugungi Foyda</h4><p id="day-p" style="color:var(--success)">0 so'm</p></div>
        <div class="stat-card"><h4>Oylik Foyda</h4><p id="month-p" style="color:var(--success)">0 so'm</p></div>
        <div class="stat-card" style="border-left-color: var(--danger);"><h4>Ombor Qiymati</h4><p id="stock-v" style="color:var(--danger)">0 so'm</p></div>
        <button onclick="resetSystem()" style="background:none; border:1px solid #334155; color:#94a3b8; padding:10px; border-radius:8px; cursor:pointer;">Tizimni tozalash</button>
    </div>
</div>

<script>
    let db = JSON.parse(localStorage.getItem('boss_db')) || { inventory: {}, sales: [] };

    function showToast() {
        const toast = document.getElementById('toast');
        toast.style.display = 'block';
        setTimeout(() => {
            toast.style.display = 'none';
        }, 2000);
    }

    function saveData() {
        localStorage.setItem('boss_db', JSON.stringify(db));
        refreshUI();
        
        document.getElementById('loader').style.visibility = 'visible';
        
        setTimeout(() => {
            document.getElementById('loader').style.visibility = 'hidden';
            showToast(); // Muvaffaqiyatli saqlandi xabarini ko'rsatish
        }, 4000);
    }

    function switchTab(e, id) {
        document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
        document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
        document.getElementById(id).classList.add('active');
        e.currentTarget.classList.add('active');
    }

    function addStock() {
        const name = document.getElementById('in-name').value.trim().toUpperCase();
        const qty = parseFloat(document.getElementById('in-qty').value);
        const unit = document.getElementById('in-unit').value;
        const price = parseFloat(document.getElementById('in-price').value);

        if(!name || isNaN(qty) || isNaN(price)) return alert("To'ldiring!");

        if(!db.inventory[name]) db.inventory[name] = { qty: 0, unit: unit, buyPrice: 0 };
        db.inventory[name].qty += qty;
        db.inventory[name].buyPrice = price;
        
        saveData();
        document.querySelectorAll('#ombor-tab input').forEach(i => i.value = "");
    }

    function makeSale() {
        const name = document.getElementById('sale-name-select').value;
        const qty = parseFloat(document.getElementById('sale-qty').value);
        const price = parseFloat(document.getElementById('sale-price').value);

        if(!name || isNaN(qty) || db.inventory[name].qty < qty) return alert("Omborda yetarli emas!");

        const profit = (price - db.inventory[name].buyPrice) * qty;
        const total = price * qty;
        
        db.inventory[name].qty -= qty;
        db.sales.unshift({ name, qty, unit: db.inventory[name].unit, total, profit, date: new Date().toISOString() });

        saveData();
        document.querySelectorAll('#savdo-tab input').forEach(i => i.value = "");
    }

    function refreshUI() {
        const now = new Date();
        let dayP = 0, monthP = 0, stockV = 0;

        const sBody = document.getElementById('stock-list');
        const sel = document.getElementById('sale-name-select');
        sBody.innerHTML = "";
        sel.innerHTML = "<option value=''>Tanlang...</option>";

        for(let k in db.inventory) {
            let i = db.inventory[k];
            stockV += (i.qty * i.buyPrice);
            sBody.innerHTML += `<tr><td><b>${k}</b></td><td>${i.qty}</td><td>${i.unit}</td><td>${i.buyPrice.toLocaleString()}</td><td>${(i.qty * i.buyPrice).toLocaleString()}</td></tr>`;
            if(i.qty > 0) sel.innerHTML += `<option value="${k}">${k} (${i.qty} ${i.unit})</option>`;
        }

        const slBody = document.getElementById('sales-list');
        slBody.innerHTML = "";
        db.sales.forEach(s => {
            const d = new Date(s.date);
            if(d.toDateString() === now.toDateString()) dayP += s.profit;
            if(d.getMonth() === now.getMonth()) monthP += s.profit;
            slBody.innerHTML += `<tr><td>${d.getHours().toString().padStart(2, '0')}:${d.getMinutes().toString().padStart(2, '0')}</td><td>${s.name}</td><td>${s.total.toLocaleString()}</td><td style="color:var(--success)">+${s.profit.toLocaleString()}</td></tr>`;
        });

        document.getElementById('day-p').innerText = dayP.toLocaleString() + " so'm";
        document.getElementById('month-p').innerText = monthP.toLocaleString() + " so'm";
        document.getElementById('stock-v').innerText = stockV.toLocaleString() + " so'm";
    }

    function resetSystem() {
        if(confirm("Barcha ma'lumotlar o'chadi! Rozimisiz?")) {
            localStorage.clear();
            location.reload();
        }
    }

    refreshUI();
</script>

</body>
</html>
