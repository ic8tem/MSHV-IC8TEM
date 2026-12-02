# -*- coding: utf-8 -*-
# MSHV-IC8TEM: translations of the strings added by IC8TEM, in the same
# languages as MSHV. Used by make_qm.py to build src/HvTranslations/ic8tem_*.qm
# (loaded by MSHV next to the original mshv_*.qm).
#
# Each entry: (context, English source, {language file id: translation}).
# Language ids = the suffixes of src/HvTranslations/mshv_<id>.qm

LANGS = ["bg", "ru", "zh", "zhhk", "eses", "caes", "ptpt", "roro", "dadk",
         "plpl", "frfr", "ptbr", "nbno", "itit", "cscz"]

P = "HvPowerSwrW"
M = "Main_Ms"
L = "HvPwrLink"
G = "HvLogW"
C = "HvTxtColor"
LS = "HvLocSrc"
LW = "HvLocSrcW"
H = "HvPskHeard"
PW = "HvQ65PileupW"
TX = "HvTxW"

def T(bg, ru, zh, zhhk, eses, caes, ptpt, roro, dadk, plpl, frfr, ptbr, nbno, itit, cscz):
    return dict(zip(LANGS, [bg, ru, zh, zhhk, eses, caes, ptpt, roro, dadk, plpl, frfr, ptbr, nbno, itit, cscz]))

MESSAGES = [
(P, "Power and SWR", T(
    "Мощност и КСВ", "Мощность и КСВ", "功率和驻波比", "功率及駐波比", "Potencia y ROE", "Potència i ROE",
    "Potência e ROE", "Putere și SWR", "Effekt og SWR", "Moc i WFS", "Puissance et ROS", "Potência e ROE",
    "Effekt og SWR", "Potenza e ROS", "Výkon a PSV")),
(M, "View Power and SWR", T(
    "Покажи мощност и КСВ", "Показать мощность и КСВ", "查看功率和驻波比", "查看功率及駐波比", "Ver potencia y ROE",
    "Mostra potència i ROE", "Ver potência e ROE", "Arată putere și SWR", "Vis effekt og SWR", "Pokaż moc i WFS",
    "Afficher puissance et ROS", "Ver potência e ROE", "Vis effekt og SWR", "Mostra Potenza e ROS", "Zobrazit výkon a PSV")),
(P, "Settings", T(
    "Настройки", "Настройки", "设置", "設定", "Ajustes", "Configuració", "Definições", "Setări", "Indstillinger",
    "Ustawienia", "Paramètres", "Configurações", "Innstillinger", "Impostazioni", "Nastavení")),
(P, "Output Power", T(
    "Изходна мощност", "Выходная мощность", "输出功率", "輸出功率", "Potencia de salida", "Potència de sortida",
    "Potência de saída", "Putere de ieșire", "Udgangseffekt", "Moc wyjściowa", "Puissance de sortie", "Potência de saída",
    "Utgangseffekt", "Potenza di uscita", "Výstupní výkon")),
(P, "Measurements while transmitting", T(
    "Измервания при предаване", "Измерения при передаче", "发射时的测量", "發射時的測量", "Medidas en transmisión",
    "Mesures en transmissió", "Medidas em transmissão", "Măsurători la emisie", "Målinger under sending",
    "Pomiary podczas nadawania", "Mesures en émission", "Medidas em transmissão", "Målinger under sending",
    "Misure in trasmissione", "Měření při vysílání")),
(P, "Decrease power", T(
    "Намали мощността", "Уменьшить мощность", "降低功率", "降低功率", "Bajar potencia", "Baixa la potència",
    "Diminuir potência", "Scade puterea", "Sænk effekten", "Zmniejsz moc", "Diminuer la puissance", "Diminuir potência",
    "Senk effekten", "Diminuisci potenza", "Snížit výkon")),
(P, "Increase power", T(
    "Увеличи мощността", "Увеличить мощность", "提高功率", "提高功率", "Subir potencia", "Puja la potència",
    "Aumentar potência", "Crește puterea", "Øg effekten", "Zwiększ moc", "Augmenter la puissance", "Aumentar potência",
    "Øk effekten", "Aumenta potenza", "Zvýšit výkon")),
(P, "Save for this band", T(
    "Запази за тази лента", "Сохранить для этого диапазона", "为此波段保存", "為此波段儲存", "Guardar para esta banda",
    "Desa per a aquesta banda", "Guardar para esta banda", "Salvează pentru această bandă", "Gem for dette bånd",
    "Zapisz dla tego pasma", "Enregistrer pour cette bande", "Salvar para esta banda", "Lagre for dette båndet",
    "Salva per questa banda", "Uložit pro toto pásmo")),
(P, "Band memory", T(
    "Памет за лентата", "Память диапазона", "波段记忆", "波段記憶", "Memoria de banda", "Memòria de banda",
    "Memória de banda", "Memorie bandă", "Båndhukommelse", "Pamięć pasma", "Mémoire de bande", "Memória de banda",
    "Båndminne", "Memoria banda", "Paměť pásma")),
(P, "Band", T(
    "Лента", "Диапазон", "波段", "波段", "Banda", "Banda", "Banda", "Bandă", "Bånd", "Pasmo", "Bande", "Banda",
    "Bånd", "Banda", "Pásmo")),
(P, "of", T(
    "от", "из", "/", "/", "de", "de", "de", "din", "af", "z", "sur", "de", "av", "di", "z")),
(P, "Tune", T(
    "Настройка", "Настройка", "调谐", "調諧", "Sintonía", "Sintonia", "Sintonia", "Acord", "Tune", "Strojenie",
    "Accord", "Sintonia", "Tune", "Tune", "Ladění")),
(P, "Stop Tune", T(
    "Спри настройката", "Остановить настройку", "停止调谐", "停止調諧", "Parar sintonía", "Atura la sintonia",
    "Parar sintonia", "Oprește acordul", "Stop tune", "Zatrzymaj strojenie", "Arrêter l'accord", "Parar sintonia",
    "Stopp tune", "Ferma Tune", "Zastavit ladění")),
(P, "Read from radio", T(
    "Прочети от радиото", "Прочитать с трансивера", "从电台读取", "從電台讀取", "Leer de la radio", "Llegeix de la ràdio",
    "Ler do rádio", "Citește din stație", "Læs fra radioen", "Odczytaj z radia", "Lire depuis la radio", "Ler do rádio",
    "Les fra radioen", "Leggi dalla radio", "Načíst z rádia")),
(P, "SWR", T(
    "КСВ", "КСВ", "驻波比", "駐波比", "ROE", "ROE", "ROE", "SWR", "SWR", "WFS", "ROS", "ROE", "SWR", "ROS", "PSV")),
(P, "Unlock", T(
    "Отключи", "Разблокировать", "解锁", "解鎖", "Desbloquear", "Desbloqueja", "Desbloquear", "Deblochează",
    "Lås op", "Odblokuj", "Débloquer", "Desbloquear", "Lås opp", "Sblocca", "Odblokovat")),
(P, "TX unlocked", T(
    "TX отключено", "TX разблокирован", "发射已解锁", "發射已解鎖", "TX desbloqueado", "TX desblocat", "TX desbloqueado",
    "TX deblocat", "TX låst op", "TX odblokowany", "TX débloqué", "TX desbloqueado", "TX låst opp", "TX sbloccato",
    "TX odblokováno")),
(P, "TX STOPPED", T(
    "TX СПРЯНО", "TX ОСТАНОВЛЕН", "发射已停止", "發射已停止", "TX DETENIDO", "TX ATURAT", "TX PARADO", "TX OPRIT",
    "TX STOPPET", "TX ZATRZYMANY", "TX ARRÊTÉ", "TX PARADO", "TX STOPPET", "TX FERMATO", "TX ZASTAVENO")),
(P, "check antenna and cables", T(
    "проверете антената и кабелите", "проверьте антенну и кабели", "请检查天线和电缆", "請檢查天線及電纜",
    "revise antena y cables", "reviseu l'antena i els cables", "verifique a antena e os cabos", "verificați antena și cablurile",
    "kontrollér antenne og kabler", "sprawdź antenę i kable", "vérifiez l'antenne et les câbles", "verifique a antena e os cabos",
    "kontroller antenne og kabler", "controlla antenna e cavi", "zkontrolujte anténu a kabely")),
(P, "TX stays blocked until you press Unlock.", T(
    "TX остава блокирано, докато не натиснете Отключи.", "TX остаётся заблокированным, пока не нажмёте «Разблокировать».",
    "在按下“解锁”之前发射保持锁定。", "按下「解鎖」之前發射保持鎖定。", "El TX queda bloqueado hasta que pulse Desbloquear.",
    "El TX queda bloquejat fins que premeu Desbloqueja.", "O TX fica bloqueado até premir Desbloquear.",
    "TX rămâne blocat până apăsați Deblochează.", "TX forbliver låst, indtil du trykker Lås op.",
    "TX pozostaje zablokowany, dopóki nie naciśniesz Odblokuj.", "Le TX reste bloqué jusqu'à ce que vous appuyiez sur Débloquer.",
    "O TX fica bloqueado até você clicar em Desbloquear.", "TX forblir låst til du trykker Lås opp.",
    "Il TX resta bloccato finché non premi Sblocca.", "TX zůstane zablokováno, dokud nestisknete Odblokovat.")),
(P, "TX blocked by the SWR protection: press Unlock", T(
    "TX е блокирано от защитата по КСВ: натиснете Отключи", "TX заблокирован защитой по КСВ: нажмите «Разблокировать»",
    "发射被驻波比保护锁定：请按“解锁”", "發射被駐波比保護鎖定：請按「解鎖」", "TX bloqueado por la protección de ROE: pulse Desbloquear",
    "TX bloquejat per la protecció de ROE: premeu Desbloqueja", "TX bloqueado pela proteção de ROE: prima Desbloquear",
    "TX blocat de protecția SWR: apăsați Deblochează", "TX låst af SWR-beskyttelsen: tryk Lås op",
    "TX zablokowany przez ochronę WFS: naciśnij Odblokuj", "TX bloqué par la protection ROS : appuyez sur Débloquer",
    "TX bloqueado pela proteção de ROE: clique em Desbloquear", "TX låst av SWR-beskyttelsen: trykk Lås opp",
    "TX bloccato dalla protezione ROS: premi Sblocca", "TX zablokováno ochranou PSV: stiskněte Odblokovat")),
(P, "Stop TX if SWR is above", T(
    "Спри TX, ако КСВ е над", "Остановить TX, если КСВ выше", "驻波比高于以下值时停止发射", "駐波比高於以下值時停止發射",
    "Detener TX si la ROE supera", "Atura el TX si la ROE supera", "Parar TX se a ROE for superior a",
    "Oprește TX dacă SWR depășește", "Stop TX hvis SWR er over", "Zatrzymaj TX, gdy WFS przekracza",
    "Arrêter le TX si le ROS dépasse", "Parar TX se a ROE passar de", "Stopp TX hvis SWR er over",
    "Ferma il TX se il ROS supera", "Zastavit TX, pokud PSV překročí")),
(P, "for more than", T(
    "за повече от", "дольше чем", "持续超过", "持續超過", "durante más de", "durant més de", "durante mais de",
    "mai mult de", "i mere end", "przez ponad", "pendant plus de", "por mais de", "i mer enn", "per più di", "déle než")),
(P, "Stop TX if SWR > %1 for %2 s", T(
    "Спри TX, ако КСВ > %1 за %2 s", "Остановить TX, если КСВ > %1 дольше %2 s", "驻波比 > %1 持续 %2 秒时停止发射",
    "駐波比 > %1 持續 %2 秒時停止發射", "Detener TX si ROE > %1 durante %2 s", "Atura el TX si ROE > %1 durant %2 s",
    "Parar TX se ROE > %1 durante %2 s", "Oprește TX dacă SWR > %1 timp de %2 s", "Stop TX hvis SWR > %1 i %2 s",
    "Zatrzymaj TX, gdy WFS > %1 przez %2 s", "Arrêter le TX si ROS > %1 pendant %2 s", "Parar TX se ROE > %1 por %2 s",
    "Stopp TX hvis SWR > %1 i %2 s", "Ferma il TX se ROS > %1 per %2 s", "Zastavit TX, pokud PSV > %1 po dobu %2 s")),
(P, "Not available: choose an Icom radio (CI-V on USB or Icom LAN) in Rig Control and start the CAT.", T(
    "Не е налично: изберете радио Icom (CI-V по USB или Icom LAN) в Rig Control и стартирайте CAT.",
    "Недоступно: выберите трансивер Icom (CI-V по USB или Icom LAN) в Rig Control и запустите CAT.",
    "不可用：请在 Rig Control 中选择 Icom 电台（USB 上的 CI-V 或 Icom LAN）并启动 CAT。",
    "不可用：請在 Rig Control 中選擇 Icom 電台（USB 上的 CI-V 或 Icom LAN）並啟動 CAT。",
    "No disponible: elija una radio Icom (CI-V por USB o Icom LAN) en Rig Control e inicie el CAT.",
    "No disponible: trieu una ràdio Icom (CI-V per USB o Icom LAN) a Rig Control i engegueu el CAT.",
    "Não disponível: escolha um rádio Icom (CI-V por USB ou Icom LAN) em Rig Control e inicie o CAT.",
    "Indisponibil: alegeți o stație Icom (CI-V pe USB sau Icom LAN) în Rig Control și porniți CAT.",
    "Ikke tilgængelig: vælg en Icom-radio (CI-V via USB eller Icom LAN) i Rig Control og start CAT.",
    "Niedostępne: wybierz radio Icom (CI-V przez USB lub Icom LAN) w Rig Control i uruchom CAT.",
    "Non disponible : choisissez une radio Icom (CI-V sur USB ou Icom LAN) dans Rig Control et démarrez le CAT.",
    "Não disponível: escolha um rádio Icom (CI-V por USB ou Icom LAN) em Rig Control e inicie o CAT.",
    "Ikke tilgjengelig: velg en Icom-radio (CI-V via USB eller Icom LAN) i Rig Control og start CAT.",
    "Non disponibile: scegli una radio Icom (CI-V su USB o Icom LAN) in Rig Control e avvia il CAT.",
    "Nedostupné: zvolte rádio Icom (CI-V přes USB nebo Icom LAN) v Rig Control a spusťte CAT.")),
(P, "Maximum power of the radio", T(
    "Максимална мощност на радиото", "Максимальная мощность трансивера", "电台最大功率", "電台最大功率",
    "Potencia máxima de la radio", "Potència màxima de la ràdio", "Potência máxima do rádio", "Puterea maximă a stației",
    "Radioens maksimale effekt", "Maksymalna moc radia", "Puissance maximale de la radio", "Potência máxima do rádio",
    "Radioens maksimale effekt", "Potenza massima della radio", "Maximální výkon rádia")),
(P, "Read the meters every", T(
    "Чети измервателите на всеки", "Читать измерители каждые", "读取仪表间隔", "讀取儀表間隔", "Leer los medidores cada",
    "Llegeix els mesuradors cada", "Ler os medidores a cada", "Citește instrumentele la fiecare", "Læs målerne hver",
    "Odczytuj mierniki co", "Lire les mesures toutes les", "Ler os medidores a cada", "Les målerne hver",
    "Leggi gli strumenti ogni", "Číst měřidla každých")),
(P, "Read only while transmitting", T(
    "Чети само при предаване", "Читать только при передаче", "仅在发射时读取", "僅在發射時讀取", "Leer solo al transmitir",
    "Llegeix només en transmetre", "Ler apenas durante a transmissão", "Citește doar la emisie", "Læs kun under sending",
    "Odczytuj tylko podczas nadawania", "Lire seulement en émission", "Ler apenas durante a transmissão",
    "Les bare under sending", "Leggi solo durante la trasmissione", "Číst jen při vysílání")),
(P, "Power per band", T(
    "Мощност за лента", "Мощность по диапазонам", "各波段功率", "各波段功率", "Potencia por banda", "Potència per banda",
    "Potência por banda", "Putere pe bandă", "Effekt pr. bånd", "Moc dla pasma", "Puissance par bande", "Potência por banda",
    "Effekt per bånd", "Potenza per banda", "Výkon pro pásmo")),
(P, "Power %", T(
    "Мощност %", "Мощность %", "功率 %", "功率 %", "Potencia %", "Potència %", "Potência %", "Putere %", "Effekt %",
    "Moc %", "Puissance %", "Potência %", "Effekt %", "Potenza %", "Výkon %")),
(P, "Tune %", T(
    "Настройка %", "Настройка %", "调谐 %", "調諧 %", "Sintonía %", "Sintonia %", "Sintonia %", "Acord %", "Tune %",
    "Strojenie %", "Accord %", "Sintonia %", "Tune %", "Tune %", "Ladění %")),
(P, "Set the stored power when the band changes", T(
    "Задай запазената мощност при смяна на лентата", "Устанавливать сохранённую мощность при смене диапазона",
    "切换波段时设置保存的功率", "切換波段時設定儲存的功率", "Aplicar la potencia guardada al cambiar de banda",
    "Aplica la potència desada en canviar de banda", "Aplicar a potência guardada ao mudar de banda",
    "Setează puterea memorată la schimbarea benzii", "Indstil den gemte effekt ved båndskift",
    "Ustaw zapisaną moc przy zmianie pasma", "Appliquer la puissance mémorisée au changement de bande",
    "Aplicar a potência salva ao trocar de banda", "Sett lagret effekt ved båndbytte",
    "Imposta la potenza memorizzata al cambio di banda", "Nastavit uložený výkon při změně pásma")),
(P, "Separate memory for each mode (e.g. 2 m MSK144 and 2 m FT8)", T(
    "Отделна памет за всеки вид (напр. 2 m MSK144 и 2 m FT8)", "Отдельная память для каждого вида (напр. 2 m MSK144 и 2 m FT8)",
    "每种模式单独记忆（例如 2 m MSK144 和 2 m FT8）", "每種模式單獨記憶（例如 2 m MSK144 及 2 m FT8）",
    "Memoria separada para cada modo (p. ej. 2 m MSK144 y 2 m FT8)", "Memòria separada per a cada mode (p. ex. 2 m MSK144 i 2 m FT8)",
    "Memória separada para cada modo (ex. 2 m MSK144 e 2 m FT8)", "Memorie separată pentru fiecare mod (ex. 2 m MSK144 și 2 m FT8)",
    "Separat hukommelse for hver mode (f.eks. 2 m MSK144 og 2 m FT8)", "Osobna pamięć dla każdego trybu (np. 2 m MSK144 i 2 m FT8)",
    "Mémoire séparée pour chaque mode (ex. 2 m MSK144 et 2 m FT8)", "Memória separada para cada modo (ex. 2 m MSK144 e 2 m FT8)",
    "Eget minne for hver mode (f.eks. 2 m MSK144 og 2 m FT8)", "Memoria separata per ogni modo (es. 2 m MSK144 e 2 m FT8)",
    "Samostatná paměť pro každý druh provozu (např. 2 m MSK144 a 2 m FT8)")),
(P, "Protection", T(
    "Защита", "Защита", "保护", "保護", "Protección", "Protecció", "Proteção", "Protecție", "Beskyttelse", "Ochrona",
    "Protection", "Proteção", "Beskyttelse", "Protezione", "Ochrana")),
(P, "Warn if ALC is above 50 % (audio too high in digital modes)", T(
    "Предупреди, ако ALC е над 50 % (твърде силен звук при цифровите видове)",
    "Предупреждать, если ALC выше 50 % (слишком высокий уровень звука в цифровых видах)",
    "ALC 高于 50 % 时警告（数字模式音频过高）", "ALC 高於 50 % 時警告（數碼模式音頻過高）",
    "Avisar si el ALC supera el 50 % (audio demasiado alto en modos digitales)",
    "Avisa si l'ALC supera el 50 % (àudio massa alt en modes digitals)",
    "Avisar se o ALC passar de 50 % (áudio demasiado alto nos modos digitais)",
    "Avertizează dacă ALC depășește 50 % (audio prea mare în modurile digitale)",
    "Advar hvis ALC er over 50 % (for højt lydniveau i digitale modes)",
    "Ostrzegaj, gdy ALC przekracza 50 % (za głośne audio w emisjach cyfrowych)",
    "Avertir si l'ALC dépasse 50 % (audio trop fort en modes numériques)",
    "Avisar se o ALC passar de 50 % (áudio alto demais nos modos digitais)",
    "Varsle hvis ALC er over 50 % (for høyt lydnivå i digitale moder)",
    "Avvisa se l'ALC supera il 50 % (audio troppo alto nei modi digitali)",
    "Varovat, pokud ALC překročí 50 % (příliš silný zvuk v digitálních druzích provozu)")),
(P, "Warn if Po stays below 50 % of the set power", T(
    "Предупреди, ако Po остава под 50 % от зададената мощност", "Предупреждать, если Po ниже 50 % заданной мощности",
    "Po 低于设定功率 50 % 时警告", "Po 低於設定功率 50 % 時警告", "Avisar si la Po queda por debajo del 50 % de la potencia ajustada",
    "Avisa si la Po queda per sota del 50 % de la potència fixada", "Avisar se a Po ficar abaixo de 50 % da potência definida",
    "Avertizează dacă Po rămâne sub 50 % din puterea setată", "Advar hvis Po forbliver under 50 % af den indstillede effekt",
    "Ostrzegaj, gdy Po pozostaje poniżej 50 % ustawionej mocy", "Avertir si la Po reste sous 50 % de la puissance réglée",
    "Avisar se a Po ficar abaixo de 50 % da potência definida", "Varsle hvis Po holder seg under 50 % av innstilt effekt",
    "Avvisa se la Po resta sotto il 50 % della potenza impostata", "Varovat, pokud Po zůstane pod 50 % nastaveného výkonu")),
(P, "With a transverter the radio measures the drive power and the SWR towards the transverter, not those at the antenna.", T(
    "С трансвертер радиото измерва мощността на възбуждане и КСВ към трансвертера, а не тези в антената.",
    "С трансвертером трансивер измеряет мощность раскачки и КСВ на входе трансвертера, а не в антенне.",
    "使用变频器时，电台测量的是驱动功率和到变频器的驻波比，而不是天线处的数值。",
    "使用變頻器時，電台測量的是推動功率及到變頻器的駐波比，而不是天線處的數值。",
    "Con un transverter la radio mide la potencia de excitación y la ROE hacia el transverter, no las de la antena.",
    "Amb un transverter la ràdio mesura la potència d'excitació i la ROE cap al transverter, no les de l'antena.",
    "Com um transverter o rádio mede a potência de excitação e a ROE para o transverter, não as da antena.",
    "Cu un transverter stația măsoară puterea de excitație și SWR spre transverter, nu pe cele de la antenă.",
    "Med en transverter måler radioen styreeffekten og SWR mod transverteren, ikke ved antennen.",
    "Z transwerterem radio mierzy moc sterującą i WFS w kierunku transwertera, a nie na antenie.",
    "Avec un transverter la radio mesure la puissance d'attaque et le ROS vers le transverter, pas ceux de l'antenne.",
    "Com um transverter o rádio mede a potência de excitação e a ROE para o transverter, não as da antena.",
    "Med en transverter måler radioen styreeffekten og SWR mot transverteren, ikke ved antennen.",
    "Con un transverter la radio misura la potenza di pilotaggio e il ROS verso il transverter, non quelli in antenna.",
    "S transvertorem rádio měří budicí výkon a PSV směrem k transvertoru, ne na anténě.")),
(P, "Po is below half of the set power", T(
    "Po е под половината от зададената мощност", "Po ниже половины заданной мощности", "Po 低于设定功率的一半",
    "Po 低於設定功率的一半", "La Po está por debajo de la mitad de la potencia ajustada",
    "La Po és per sota de la meitat de la potència fixada", "A Po está abaixo de metade da potência definida",
    "Po este sub jumătate din puterea setată", "Po er under halvdelen af den indstillede effekt",
    "Po jest poniżej połowy ustawionej mocy", "La Po est inférieure à la moitié de la puissance réglée",
    "A Po está abaixo da metade da potência definida", "Po er under halvparten av innstilt effekt",
    "La Po è sotto la metà della potenza impostata", "Po je pod polovinou nastaveného výkonu")),
(P, "ALC above 50 %: lower the audio level", T(
    "ALC над 50 %: намалете нивото на звука", "ALC выше 50 %: уменьшите уровень звука", "ALC 高于 50 %：请降低音频电平",
    "ALC 高於 50 %：請降低音頻電平", "ALC por encima del 50 %: baje el nivel de audio", "ALC per sobre del 50 %: abaixeu el nivell d'àudio",
    "ALC acima de 50 %: baixe o nível de áudio", "ALC peste 50 %: reduceți nivelul audio", "ALC over 50 %: sænk lydniveauet",
    "ALC powyżej 50 %: zmniejsz poziom audio", "ALC au-dessus de 50 % : baissez le niveau audio",
    "ALC acima de 50 %: abaixe o nível de áudio", "ALC over 50 %: senk lydnivået", "ALC sopra il 50 %: abbassa il livello audio",
    "ALC nad 50 %: snižte úroveň zvuku")),
(P, "CAT Log", T(
    "CAT дневник", "Журнал CAT", "CAT 日志", "CAT 記錄", "Registro CAT", "Registre CAT", "Registo CAT", "Jurnal CAT",
    "CAT-log", "Dziennik CAT", "Journal CAT", "Registro CAT", "CAT-logg", "Registro CAT", "Záznam CAT")),
(P, "CI-V frames of power and meters sent to the radio and its answers. FA = the radio refused the command (NG).", T(
    "CI-V кадри за мощност и измерватели, изпратени към радиото, и неговите отговори. FA = радиото отказа командата (NG).",
    "Кадры CI-V мощности и измерителей, отправленные трансиверу, и его ответы. FA = трансивер отклонил команду (NG).",
    "发送到电台的功率和仪表 CI-V 帧及其应答。FA = 电台拒绝了命令（NG）。",
    "發送到電台的功率及儀表 CI-V 幀及其應答。FA = 電台拒絕了命令（NG）。",
    "Tramas CI-V de potencia y medidores enviadas a la radio y sus respuestas. FA = la radio rechazó el comando (NG).",
    "Trames CI-V de potència i mesuradors enviades a la ràdio i les seves respostes. FA = la ràdio ha rebutjat l'ordre (NG).",
    "Tramas CI-V de potência e medidores enviadas ao rádio e as suas respostas. FA = o rádio recusou o comando (NG).",
    "Cadre CI-V de putere și instrumente trimise stației și răspunsurile ei. FA = stația a refuzat comanda (NG).",
    "CI-V-rammer for effekt og målere sendt til radioen og dens svar. FA = radioen afviste kommandoen (NG).",
    "Ramki CI-V mocy i mierników wysłane do radia oraz jego odpowiedzi. FA = radio odrzuciło polecenie (NG).",
    "Trames CI-V de puissance et de mesures envoyées à la radio et ses réponses. FA = la radio a refusé la commande (NG).",
    "Quadros CI-V de potência e medidores enviados ao rádio e suas respostas. FA = o rádio recusou o comando (NG).",
    "CI-V-rammer for effekt og målere sendt til radioen og svarene. FA = radioen avviste kommandoen (NG).",
    "Frame CI-V di potenza e strumenti inviati alla radio e le sue risposte. FA = la radio ha rifiutato il comando (NG).",
    "Rámce CI-V výkonu a měřidel odeslané do rádia a jeho odpovědi. FA = rádio příkaz odmítlo (NG).")),
(P, "Read now (power and meters)", T(
    "Прочети сега (мощност и измерватели)", "Прочитать сейчас (мощность и измерители)", "立即读取（功率和仪表）",
    "立即讀取（功率及儀表）", "Leer ahora (potencia y medidores)", "Llegeix ara (potència i mesuradors)",
    "Ler agora (potência e medidores)", "Citește acum (putere și instrumente)", "Læs nu (effekt og målere)",
    "Odczytaj teraz (moc i mierniki)", "Lire maintenant (puissance et mesures)", "Ler agora (potência e medidores)",
    "Les nå (effekt og målere)", "Leggi ora (potenza e strumenti)", "Načíst nyní (výkon a měřidla)")),
(P, "Clear", T("Изчисти", "Очистить", "清除", "清除", "Borrar", "Esborra", "Limpar", "Șterge", "Ryd", "Wyczyść",
    "Effacer", "Limpar", "Tøm", "Cancella", "Vymazat")),
(P, "Copy", T("Копирай", "Копировать", "复制", "複製", "Copiar", "Copia", "Copiar", "Copiază", "Kopiér", "Kopiuj",
    "Copier", "Copiar", "Kopier", "Copia", "Kopírovat")),
(P, "Pause", T("Пауза", "Пауза", "暂停", "暫停", "Pausa", "Pausa", "Pausa", "Pauză", "Pause", "Wstrzymaj",
    "Pause", "Pausar", "Pause", "Pausa", "Pozastavit")),
(P, "not sent: Power and SWR not available with this rig", T(
    "не е изпратено: мощност и КСВ не са налични за това радио", "не отправлено: мощность и КСВ недоступны для этого трансивера",
    "未发送：此电台不支持功率和驻波比", "未發送：此電台不支援功率及駐波比", "no enviado: potencia y ROE no disponibles con esta radio",
    "no enviat: potència i ROE no disponibles amb aquesta ràdio", "não enviado: potência e ROE não disponíveis com este rádio",
    "netrimis: putere și SWR indisponibile cu această stație", "ikke sendt: effekt og SWR er ikke tilgængelig med denne radio",
    "nie wysłano: moc i WFS niedostępne dla tego radia", "non envoyé : puissance et ROS non disponibles avec cette radio",
    "não enviado: potência e ROE indisponíveis com este rádio", "ikke sendt: effekt og SWR er ikke tilgjengelig med denne radioen",
    "non inviato: Potenza e ROS non disponibile con questa radio", "neodesláno: výkon a PSV nejsou s tímto rádiem dostupné")),
(P, "NG: the radio refused the command", T(
    "NG: радиото отказа командата", "NG: трансивер отклонил команду", "NG：电台拒绝了命令", "NG：電台拒絕了命令",
    "NG: la radio rechazó el comando", "NG: la ràdio ha rebutjat l'ordre", "NG: o rádio recusou o comando",
    "NG: stația a refuzat comanda", "NG: radioen afviste kommandoen", "NG: radio odrzuciło polecenie",
    "NG : la radio a refusé la commande", "NG: o rádio recusou o comando", "NG: radioen avviste kommandoen",
    "NG: la radio ha rifiutato il comando", "NG: rádio příkaz odmítlo")),
(P, "read RF power", T("чети RF мощност", "чтение мощности RF", "读取射频功率", "讀取射頻功率", "leer potencia RF",
    "llegeix potència RF", "ler potência RF", "citește puterea RF", "læs RF-effekt", "odczyt mocy RF", "lire puissance RF",
    "ler potência RF", "les RF-effekt", "leggi potenza RF", "čtení výkonu RF")),
(P, "read Po", T("чети Po", "чтение Po", "读取 Po", "讀取 Po", "leer Po", "llegeix Po", "ler Po", "citește Po", "læs Po",
    "odczyt Po", "lire Po", "ler Po", "les Po", "leggi Po", "čtení Po")),
(P, "read SWR", T("чети КСВ", "чтение КСВ", "读取驻波比", "讀取駐波比", "leer ROE", "llegeix ROE", "ler ROE", "citește SWR",
    "læs SWR", "odczyt WFS", "lire ROS", "ler ROE", "les SWR", "leggi ROS", "čtení PSV")),
(P, "read ALC", T("чети ALC", "чтение ALC", "读取 ALC", "讀取 ALC", "leer ALC", "llegeix ALC", "ler ALC", "citește ALC",
    "læs ALC", "odczyt ALC", "lire ALC", "ler ALC", "les ALC", "leggi ALC", "čtení ALC")),
(P, "RF power", T("RF мощност", "Мощность RF", "射频功率", "射頻功率", "Potencia RF", "Potència RF", "Potência RF",
    "Putere RF", "RF-effekt", "Moc RF", "Puissance RF", "Potência RF", "RF-effekt", "Potenza RF", "Výkon RF")),
# ---- ic8tem.15: own connection of the Power & SWR window
(P, "Or, in Settings, Connection: Hamlib rigctld (any radio) or Icom CI-V on its own serial port, also without the MSHV CAT.", T(
    "Или в Настройки, Връзка: Hamlib rigctld (всяко радио) или Icom CI-V на собствен сериен порт, и без CAT на MSHV.",
    "Или в Настройки, Подключение: Hamlib rigctld (любой трансивер) или Icom CI-V на своём COM-порту, и без CAT MSHV.",
    "或在设置的连接中选择：Hamlib rigctld（任何电台）或独立串口上的 Icom CI-V，无需 MSHV CAT。",
    "或在設定的連線中選擇：Hamlib rigctld（任何電台）或獨立串列埠上的 Icom CI-V，無需 MSHV CAT。",
    "O bien, en Ajustes, Conexión: Hamlib rigctld (cualquier radio) o Icom CI-V en su propio puerto serie, también sin el CAT de MSHV.",
    "O bé, a Configuració, Connexió: Hamlib rigctld (qualsevol ràdio) o Icom CI-V al seu propi port sèrie, també sense el CAT de MSHV.",
    "Ou, em Definições, Ligação: Hamlib rigctld (qualquer rádio) ou Icom CI-V na sua própria porta série, também sem o CAT do MSHV.",
    "Sau, în Setări, Conexiune: Hamlib rigctld (orice stație) sau Icom CI-V pe portul serial propriu, și fără CAT-ul MSHV.",
    "Eller, under Indstillinger, Forbindelse: Hamlib rigctld (enhver radio) eller Icom CI-V på sin egen serielle port, også uden MSHV CAT.",
    "Lub w Ustawieniach, Połączenie: Hamlib rigctld (dowolne radio) albo Icom CI-V na własnym porcie szeregowym, także bez CAT MSHV.",
    "Ou, dans Paramètres, Connexion : Hamlib rigctld (toute radio) ou Icom CI-V sur son propre port série, même sans le CAT de MSHV.",
    "Ou, em Configurações, Conexão: Hamlib rigctld (qualquer rádio) ou Icom CI-V em sua própria porta serial, também sem o CAT do MSHV.",
    "Eller, under Innstillinger, Tilkobling: Hamlib rigctld (hvilken som helst radio) eller Icom CI-V på egen seriell port, også uten MSHV CAT.",
    "Oppure, in Impostazioni, Connessione: Hamlib rigctld (qualsiasi radio) o Icom CI-V su una porta seriale propria, anche senza il CAT di MSHV.",
    "Nebo v Nastavení, Připojení: Hamlib rigctld (jakékoli rádio) nebo Icom CI-V na vlastním sériovém portu, i bez CAT MSHV.")),
(P, "Connection", T("Връзка", "Подключение", "连接", "連線", "Conexión", "Connexió", "Ligação", "Conexiune", "Forbindelse",
    "Połączenie", "Connexion", "Conexão", "Tilkobling", "Connessione", "Připojení")),
(P, "MSHV CAT (Icom CI-V on USB or Icom LAN)", T(
    "CAT на MSHV (Icom CI-V по USB или Icom LAN)", "CAT MSHV (Icom CI-V по USB или Icom LAN)", "MSHV CAT（USB 上的 Icom CI-V 或 Icom LAN）",
    "MSHV CAT（USB 上的 Icom CI-V 或 Icom LAN）", "CAT de MSHV (Icom CI-V por USB o Icom LAN)", "CAT de MSHV (Icom CI-V per USB o Icom LAN)",
    "CAT do MSHV (Icom CI-V por USB ou Icom LAN)", "CAT MSHV (Icom CI-V pe USB sau Icom LAN)", "MSHV CAT (Icom CI-V via USB eller Icom LAN)",
    "CAT MSHV (Icom CI-V przez USB lub Icom LAN)", "CAT de MSHV (Icom CI-V en USB ou Icom LAN)", "CAT do MSHV (Icom CI-V via USB ou Icom LAN)",
    "MSHV CAT (Icom CI-V via USB eller Icom LAN)", "CAT di MSHV (Icom CI-V su USB o Icom LAN)", "CAT MSHV (Icom CI-V přes USB nebo Icom LAN)")),
(P, "Hamlib rigctld (TCP) - any radio, also without the MSHV CAT", T(
    "Hamlib rigctld (TCP) - всяко радио, и без CAT на MSHV", "Hamlib rigctld (TCP) - любой трансивер, и без CAT MSHV",
    "Hamlib rigctld (TCP) - 任何电台，无需 MSHV CAT", "Hamlib rigctld (TCP) - 任何電台，無需 MSHV CAT",
    "Hamlib rigctld (TCP) - cualquier radio, también sin el CAT de MSHV", "Hamlib rigctld (TCP) - qualsevol ràdio, també sense el CAT de MSHV",
    "Hamlib rigctld (TCP) - qualquer rádio, também sem o CAT do MSHV", "Hamlib rigctld (TCP) - orice stație, și fără CAT-ul MSHV",
    "Hamlib rigctld (TCP) - enhver radio, også uden MSHV CAT", "Hamlib rigctld (TCP) - dowolne radio, także bez CAT MSHV",
    "Hamlib rigctld (TCP) - toute radio, même sans le CAT de MSHV", "Hamlib rigctld (TCP) - qualquer rádio, também sem o CAT do MSHV",
    "Hamlib rigctld (TCP) - hvilken som helst radio, også uten MSHV CAT", "Hamlib rigctld (TCP) - qualsiasi radio, anche senza il CAT di MSHV",
    "Hamlib rigctld (TCP) - jakékoli rádio, i bez CAT MSHV")),
(P, "Icom CI-V on its own serial port, without the MSHV CAT", T(
    "Icom CI-V на собствен сериен порт, без CAT на MSHV", "Icom CI-V на своём COM-порту, без CAT MSHV", "独立串口上的 Icom CI-V，无需 MSHV CAT",
    "獨立串列埠上的 Icom CI-V，無需 MSHV CAT", "Icom CI-V en su propio puerto serie, sin el CAT de MSHV",
    "Icom CI-V al seu propi port sèrie, sense el CAT de MSHV", "Icom CI-V na sua própria porta série, sem o CAT do MSHV",
    "Icom CI-V pe portul serial propriu, fără CAT-ul MSHV", "Icom CI-V på sin egen serielle port, uden MSHV CAT",
    "Icom CI-V na własnym porcie szeregowym, bez CAT MSHV", "Icom CI-V sur son propre port série, sans le CAT de MSHV",
    "Icom CI-V em sua própria porta serial, sem o CAT do MSHV", "Icom CI-V på egen seriell port, uten MSHV CAT",
    "Icom CI-V su una porta seriale propria, senza il CAT di MSHV", "Icom CI-V na vlastním sériovém portu, bez CAT MSHV")),
(P, "Refresh", T("Обнови", "Обновить", "刷新", "重新整理", "Actualizar", "Actualitza", "Atualizar", "Reîmprospătează", "Opdater",
    "Odśwież", "Actualiser", "Atualizar", "Oppdater", "Aggiorna", "Obnovit")),
(P, "Connect", T("Свържи", "Подключить", "连接", "連線", "Conectar", "Connecta", "Ligar", "Conectează", "Forbind", "Połącz",
    "Connecter", "Conectar", "Koble til", "Connetti", "Připojit")),
(P, "Port", T("Порт", "Порт", "端口", "埠", "Puerto", "Port", "Porta", "Port", "Port", "Port", "Port", "Porta", "Port", "Porta", "Port")),
(P, "Address", T("Адрес", "Адрес", "地址", "位址", "Dirección", "Adreça", "Endereço", "Adresă", "Adresse", "Adres", "Adresse",
    "Endereço", "Adresse", "Indirizzo", "Adresa")),
(P, "CI-V address of the radio in hex: IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC", T(
    "CI-V адрес на радиото (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "CI-V адрес трансивера (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "电台的 CI-V 地址（十六进制）：IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "電台的 CI-V 位址（十六進位）：IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Dirección CI-V de la radio (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Adreça CI-V de la ràdio (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Endereço CI-V do rádio (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Adresa CI-V a stației (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Radioens CI-V-adresse (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Adres CI-V radia (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Adresse CI-V de la radio (hex) : IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Endereço CI-V do rádio (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Radioens CI-V-adresse (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "Indirizzo CI-V della radio (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC",
    "CI-V adresa rádia (hex): IC-7300 94, IC-7300MK2 B6, IC-7610 98, IC-705 A4, IC-9700 A2, IC-7100 88, IC-905 AC")),
(P, "A serial port can be used by one program only: with the own CI-V port the MSHV CAT must use another port or be off. Hamlib rigctld can be shared by several programs (e.g. rigctld -m 3073 -r COM5 -s 115200 for the IC-7300).", T(
    "Сериен порт може да се ползва само от една програма: със собствен CI-V порт CAT на MSHV трябва да е на друг порт или изключен. Hamlib rigctld може да се споделя от няколко програми (напр. rigctld -m 3073 -r COM5 -s 115200 за IC-7300).",
    "COM-порт может использовать только одна программа: при своём порту CI-V CAT MSHV должен быть на другом порту или выключен. Hamlib rigctld могут использовать несколько программ (напр. rigctld -m 3073 -r COM5 -s 115200 для IC-7300).",
    "一个串口只能由一个程序使用：使用独立 CI-V 端口时，MSHV CAT 必须使用其他端口或关闭。Hamlib rigctld 可由多个程序共享（例如 IC-7300：rigctld -m 3073 -r COM5 -s 115200）。",
    "一個串列埠只能由一個程式使用：使用獨立 CI-V 埠時，MSHV CAT 必須使用其他埠或關閉。Hamlib rigctld 可由多個程式共用（例如 IC-7300：rigctld -m 3073 -r COM5 -s 115200）。",
    "Un puerto serie solo puede usarlo un programa: con el puerto CI-V propio el CAT de MSHV debe usar otro puerto o estar apagado. Hamlib rigctld se puede compartir entre varios programas (p. ej. rigctld -m 3073 -r COM5 -s 115200 para el IC-7300).",
    "Un port sèrie només el pot fer servir un programa: amb el port CI-V propi el CAT de MSHV ha d'usar un altre port o estar aturat. Hamlib rigctld es pot compartir entre diversos programes (p. ex. rigctld -m 3073 -r COM5 -s 115200 per a l'IC-7300).",
    "Uma porta série só pode ser usada por um programa: com a porta CI-V própria o CAT do MSHV deve usar outra porta ou estar desligado. O Hamlib rigctld pode ser partilhado por vários programas (ex. rigctld -m 3073 -r COM5 -s 115200 para o IC-7300).",
    "Un port serial poate fi folosit de un singur program: cu portul CI-V propriu CAT-ul MSHV trebuie să folosească alt port sau să fie oprit. Hamlib rigctld poate fi partajat de mai multe programe (ex. rigctld -m 3073 -r COM5 -s 115200 pentru IC-7300).",
    "En seriel port kan kun bruges af ét program: med egen CI-V-port skal MSHV CAT bruge en anden port eller være slukket. Hamlib rigctld kan deles af flere programmer (f.eks. rigctld -m 3073 -r COM5 -s 115200 til IC-7300).",
    "Port szeregowy może używać tylko jeden program: przy własnym porcie CI-V CAT MSHV musi używać innego portu lub być wyłączony. Hamlib rigctld może być współdzielony przez kilka programów (np. rigctld -m 3073 -r COM5 -s 115200 dla IC-7300).",
    "Un port série ne peut être utilisé que par un seul programme : avec le port CI-V propre, le CAT de MSHV doit utiliser un autre port ou être arrêté. Hamlib rigctld peut être partagé par plusieurs programmes (ex. rigctld -m 3073 -r COM5 -s 115200 pour l'IC-7300).",
    "Uma porta serial só pode ser usada por um programa: com a porta CI-V própria o CAT do MSHV deve usar outra porta ou estar desligado. O Hamlib rigctld pode ser compartilhado por vários programas (ex. rigctld -m 3073 -r COM5 -s 115200 para o IC-7300).",
    "En seriell port kan bare brukes av ett program: med egen CI-V-port må MSHV CAT bruke en annen port eller være av. Hamlib rigctld kan deles av flere programmer (f.eks. rigctld -m 3073 -r COM5 -s 115200 for IC-7300).",
    "Una porta seriale può essere usata da un solo programma: con la porta CI-V propria il CAT di MSHV deve usare un'altra porta o essere spento. Hamlib rigctld può essere condiviso da più programmi (es. rigctld -m 3073 -r COM5 -s 115200 per l'IC-7300).",
    "Sériový port může používat jen jeden program: s vlastním portem CI-V musí CAT MSHV používat jiný port nebo být vypnutý. Hamlib rigctld může sdílet více programů (např. rigctld -m 3073 -r COM5 -s 115200 pro IC-7300).")),
(L, "cannot open the port (used by another program?)", T(
    "портът не може да се отвори (ползва го друга програма?)", "не удаётся открыть порт (занят другой программой?)", "无法打开端口（被其他程序占用？）",
    "無法開啟埠（被其他程式佔用？）", "no se puede abrir el puerto (¿lo usa otro programa?)", "no es pot obrir el port (el fa servir un altre programa?)",
    "não é possível abrir a porta (usada por outro programa?)", "portul nu poate fi deschis (folosit de alt program?)",
    "porten kan ikke åbnes (bruges af et andet program?)", "nie można otworzyć portu (używany przez inny program?)",
    "impossible d'ouvrir le port (utilisé par un autre programme ?)", "não foi possível abrir a porta (usada por outro programa?)",
    "porten kan ikke åpnes (brukes av et annet program?)", "impossibile aprire la porta (usata da un altro programma?)",
    "port nelze otevřít (používá ho jiný program?)")),
(L, "address", T("адрес", "адрес", "地址", "位址", "dirección", "adreça", "endereço", "adresă", "adresse", "adres", "adresse",
    "endereço", "adresse", "indirizzo", "adresa")),
(L, "no answer", T("няма отговор", "нет ответа", "无应答", "無應答", "sin respuesta", "sense resposta", "sem resposta",
    "niciun răspuns", "intet svar", "brak odpowiedzi", "pas de réponse", "sem resposta", "ikke noe svar", "nessuna risposta",
    "bez odpovědi")),
(L, "the radio does not answer (check CI-V address and baud rate)", T(
    "радиото не отговаря (проверете CI-V адреса и скоростта)", "трансивер не отвечает (проверьте адрес CI-V и скорость)",
    "电台无应答（请检查 CI-V 地址和波特率）", "電台無應答（請檢查 CI-V 位址和鮑率）", "la radio no responde (compruebe la dirección CI-V y la velocidad)",
    "la ràdio no respon (comproveu l'adreça CI-V i la velocitat)", "o rádio não responde (verifique o endereço CI-V e a velocidade)",
    "stația nu răspunde (verificați adresa CI-V și viteza)", "radioen svarer ikke (kontrollér CI-V-adresse og hastighed)",
    "radio nie odpowiada (sprawdź adres CI-V i prędkość)", "la radio ne répond pas (vérifiez l'adresse CI-V et la vitesse)",
    "o rádio não responde (verifique o endereço CI-V e a velocidade)", "radioen svarer ikke (sjekk CI-V-adresse og hastighet)",
    "la radio non risponde (controlla indirizzo CI-V e velocità)", "rádio neodpovídá (zkontrolujte adresu CI-V a rychlost)")),
(L, "retry in 5 s", T("нов опит след 5 s", "повтор через 5 с", "5 秒后重试", "5 秒後重試", "reintento en 5 s", "nou intent en 5 s",
    "nova tentativa em 5 s", "reîncercare în 5 s", "nyt forsøg om 5 s", "ponowna próba za 5 s", "nouvel essai dans 5 s",
    "nova tentativa em 5 s", "nytt forsøk om 5 s", "nuovo tentativo tra 5 s", "nový pokus za 5 s")),
(L, "the radio answers with address", T("радиото отговаря с адрес", "трансивер отвечает с адресом", "电台应答地址为",
    "電台應答位址為", "la radio responde con la dirección", "la ràdio respon amb l'adreça", "o rádio responde com o endereço",
    "stația răspunde cu adresa", "radioen svarer med adressen", "radio odpowiada z adresem", "la radio répond avec l'adresse",
    "o rádio responde com o endereço", "radioen svarer med adressen", "la radio risponde con l'indirizzo", "rádio odpovídá s adresou")),
(L, "set it in Settings", T("задайте го в Настройки", "укажите его в Настройках", "请在设置中设定", "請在設定中設定",
    "configúrela en Ajustes", "configureu-la a Configuració", "defina-o em Definições", "setați-o în Setări", "angiv den i Indstillinger",
    "ustaw go w Ustawieniach", "réglez-la dans Paramètres", "defina-o em Configurações", "angi den i Innstillinger",
    "impostalo in Impostazioni", "nastavte ji v Nastavení")),
(G, "Find And Delete Duplicate QSOs", T("Намери и изтрий дублираните QSO", "Найти и удалить повторные QSO", "查找并删除重复 QSO",
    "查找並刪除重複 QSO", "Buscar y borrar QSO duplicados", "Cerca i esborra QSO duplicats", "Procurar e apagar QSO duplicados",
    "Găsește și șterge QSO duplicate", "Find og slet dublerede QSO'er", "Znajdź i usuń zduplikowane QSO", "Rechercher et supprimer les QSO en double",
    "Procurar e excluir QSOs duplicados", "Finn og slett dupliserte QSO-er", "Trova e cancella i QSO doppi", "Najít a smazat duplicitní QSO")),
(G, "Duplicate QSOs", T("Дублирани QSO", "Повторные QSO", "重复 QSO", "重複 QSO", "QSO duplicados", "QSO duplicats", "QSO duplicados",
    "QSO duplicate", "Dublerede QSO'er", "Zduplikowane QSO", "QSO en double", "QSOs duplicados", "Dupliserte QSO-er", "QSO doppi", "Duplicitní QSO")),
(G, "Duplicates are QSOs with the same callsign, band and mode, and:", T(
    "Дублирани са QSO със същия позивен, лента и вид, и:", "Повторные — это QSO с тем же позывным, диапазоном и видом, и:",
    "重复是指呼号、波段和模式相同，并且：", "重複是指呼號、波段和模式相同，並且：", "Son duplicados los QSO con el mismo indicativo, banda y modo, y:",
    "Són duplicats els QSO amb el mateix indicatiu, banda i mode, i:", "São duplicados os QSO com o mesmo indicativo, banda e modo, e:",
    "Sunt duplicate QSO-urile cu același indicativ, bandă și mod, și:", "Dubletter er QSO'er med samme kaldesignal, bånd og mode, og:",
    "Duplikaty to QSO z tym samym znakiem, pasmem i emisją, oraz:", "Les doublons sont les QSO avec le même indicatif, bande et mode, et :",
    "São duplicados os QSOs com o mesmo indicativo, banda e modo, e:", "Duplikater er QSO-er med samme kallesignal, bånd og mode, og:",
    "Sono doppi i QSO con lo stesso nominativo, banda e modo, e:", "Duplicitní jsou QSO se stejnou značkou, pásmem a druhem provozu, a:")),
(G, "the same start time (identical QSOs)", T("същото начално време (еднакви QSO)", "то же время начала (одинаковые QSO)",
    "相同的开始时间（完全相同的 QSO）", "相同的開始時間（完全相同的 QSO）", "la misma hora de inicio (QSO idénticos)", "la mateixa hora d'inici (QSO idèntics)",
    "a mesma hora de início (QSO idênticos)", "aceeași oră de început (QSO identice)", "samme starttid (identiske QSO'er)",
    "ten sam czas rozpoczęcia (identyczne QSO)", "la même heure de début (QSO identiques)", "o mesmo horário de início (QSOs idênticos)",
    "samme starttid (identiske QSO-er)", "la stessa ora di inizio (QSO identici)", "stejný čas začátku (shodná QSO)")),
(G, "start within", T("начало в рамките на", "начало в пределах", "开始时间相差不超过", "開始時間相差不超過", "inicio dentro de",
    "inici dins de", "início dentro de", "început în interval de", "start inden for", "początek w ciągu", "début à moins de",
    "início dentro de", "start innen", "inizio entro", "začátek do")),
(G, "the same UTC day", T("същия ден UTC", "тот же день UTC", "同一 UTC 日", "同一 UTC 日", "el mismo día UTC", "el mateix dia UTC",
    "o mesmo dia UTC", "aceeași zi UTC", "samme UTC-dag", "ten sam dzień UTC", "le même jour UTC", "o mesmo dia UTC", "samme UTC-dag",
    "lo stesso giorno UTC", "stejný den UTC")),
(G, "In every group the most complete QSO is kept (locator, reports, comment). The others are selected in the log and you confirm before they are deleted. Make a log backup first (Menu > Create Log Backup).", T(
    "Във всяка група се запазва най-пълното QSO (локатор, рапорти, коментар). Останалите се маркират в лога и потвърждавате преди изтриването. Първо направете резервно копие (Menu > Create Log Backup).",
    "В каждой группе сохраняется самое полное QSO (локатор, рапорты, комментарий). Остальные выделяются в логе, и вы подтверждаете удаление. Сначала сделайте резервную копию (Menu > Create Log Backup).",
    "每组保留最完整的 QSO（网格、报告、备注）。其余的在日志中被选中，删除前需要您确认。请先备份日志（Menu > Create Log Backup）。",
    "每組保留最完整的 QSO（網格、報告、備註）。其餘的在日誌中被選取，刪除前需要您確認。請先備份日誌（Menu > Create Log Backup）。",
    "En cada grupo se conserva el QSO más completo (locator, reportes, comentario). Los demás se seleccionan en el log y usted confirma antes de borrarlos. Haga antes una copia del log (Menu > Create Log Backup).",
    "En cada grup es conserva el QSO més complet (locator, reports, comentari). Els altres se seleccionen al log i confirmeu abans d'esborrar-los. Feu abans una còpia del log (Menu > Create Log Backup).",
    "Em cada grupo mantém-se o QSO mais completo (locator, relatórios, comentário). Os outros são selecionados no log e confirma antes de serem apagados. Faça antes uma cópia do log (Menu > Create Log Backup).",
    "În fiecare grup se păstrează QSO-ul cel mai complet (locator, rapoarte, comentariu). Celelalte sunt selectate în log și confirmați înainte de ștergere. Faceți întâi o copie a logului (Menu > Create Log Backup).",
    "I hver gruppe beholdes den mest komplette QSO (lokator, rapporter, kommentar). De andre markeres i loggen, og du bekræfter før de slettes. Lav først en backup af loggen (Menu > Create Log Backup).",
    "W każdej grupie zachowywane jest najpełniejsze QSO (lokator, raporty, komentarz). Pozostałe są zaznaczane w logu i potwierdzasz przed usunięciem. Najpierw zrób kopię logu (Menu > Create Log Backup).",
    "Dans chaque groupe le QSO le plus complet est conservé (locator, reports, commentaire). Les autres sont sélectionnés dans le log et vous confirmez avant leur suppression. Faites d'abord une sauvegarde du log (Menu > Create Log Backup).",
    "Em cada grupo é mantido o QSO mais completo (locator, reportagens, comentário). Os outros são selecionados no log e você confirma antes de excluí-los. Faça antes um backup do log (Menu > Create Log Backup).",
    "I hver gruppe beholdes den mest komplette QSO-en (lokator, rapporter, kommentar). De andre merkes i loggen, og du bekrefter før de slettes. Ta først en sikkerhetskopi av loggen (Menu > Create Log Backup).",
    "In ogni gruppo viene tenuto il QSO più completo (locatore, rapporti, commento). Gli altri vengono selezionati nel log e confermi prima della cancellazione. Fai prima un backup del log (Menu > Create Log Backup).",
    "V každé skupině se ponechá nejúplnější QSO (lokátor, reporty, komentář). Ostatní se označí v logu a před smazáním potvrdíte. Nejprve si udělejte zálohu logu (Menu > Create Log Backup).")),
(G, "No duplicate QSOs found.", T("Няма дублирани QSO.", "Повторных QSO не найдено.", "未找到重复 QSO。", "未找到重複 QSO。",
    "No se encontraron QSO duplicados.", "No s'han trobat QSO duplicats.", "Não foram encontrados QSO duplicados.", "Nu s-au găsit QSO duplicate.",
    "Ingen dublerede QSO'er fundet.", "Nie znaleziono zduplikowanych QSO.", "Aucun QSO en double trouvé.", "Nenhum QSO duplicado encontrado.",
    "Ingen dupliserte QSO-er funnet.", "Nessun QSO doppio trovato.", "Nebyla nalezena žádná duplicitní QSO.")),
(C, "Worked in the log on other bands or modes", T("Работени в лога на други ленти или видове", "Работали в логе на других диапазонах или видах",
    "日志中在其他波段或模式已通联", "日誌中在其他波段或模式已通聯", "Trabajados en el log en otras bandas o modos", "Treballats al log en altres bandes o modes",
    "Trabalhados no log noutras bandas ou modos", "Lucrați în log pe alte benzi sau moduri", "Kørt i loggen på andre bånd eller modes",
    "Zrobione w logu na innych pasmach lub emisjach", "Contactés dans le log sur d'autres bandes ou modes", "Trabalhados no log em outras bandas ou modos",
    "Kjørt i loggen på andre bånd eller moduser", "Collegati nel log su altre bande o modi", "Spojení v logu na jiných pásmech nebo druzích provozu")),
(C, "Calls already in the log, but not marked as QSO B4 for this band and mode", T(
    "Позивни, които вече са в лога, но не са QSO B4 за тази лента и вид", "Позывные уже в логе, но не QSO B4 для этого диапазона и вида",
    "已在日志中、但在此波段和模式下未标记为 QSO B4 的呼号", "已在日誌中、但在此波段和模式下未標記為 QSO B4 的呼號",
    "Indicativos ya en el log, pero no marcados como QSO B4 para esta banda y modo", "Indicatius ja al log, però no marcats com a QSO B4 per a aquesta banda i mode",
    "Indicativos já no log, mas não marcados como QSO B4 para esta banda e modo", "Indicative deja în log, dar nemarcate QSO B4 pentru această bandă și mod",
    "Kaldesignaler i loggen, men ikke markeret som QSO B4 for dette bånd og mode", "Znaki już w logu, ale nieoznaczone jako QSO B4 dla tego pasma i emisji",
    "Indicatifs déjà dans le log, mais pas marqués QSO B4 pour cette bande et ce mode", "Indicativos já no log, mas não marcados como QSO B4 para esta banda e modo",
    "Kallesignaler i loggen, men ikke merket som QSO B4 for dette båndet og modusen", "Nominativi già nel log, ma non segnati come QSO B4 per questa banda e modo",
    "Značky už v logu, ale neoznačené jako QSO B4 pro toto pásmo a druh provozu")),
(C, "New grids only", T("Само нови локатори", "Только новые локаторы", "仅新网格", "僅新網格", "Solo locators nuevos", "Només locators nous",
    "Só locators novos", "Doar locatoare noi", "Kun nye lokatorer", "Tylko nowe lokatory", "Nouveaux locators seulement", "Só locators novos",
    "Bare nye lokatorer", "Solo locatori nuovi", "Jen nové lokátory")),
(C, "The grid color marks only the grids not yet in the log (needs B4 Grid in MSG)", T(
    "Цветът на локатора маркира само локаторите, които още ги няма в лога (нужно е B4 Grid in MSG)",
    "Цвет локатора отмечает только локаторы, которых ещё нет в логе (нужно B4 Grid in MSG)",
    "网格颜色只标记日志中尚未有的网格（需要 B4 Grid in MSG）", "網格顏色只標記日誌中尚未有的網格（需要 B4 Grid in MSG）",
    "El color del locator marca solo los locators que aún no están en el log (requiere B4 Grid in MSG)",
    "El color del locator marca només els locators que encara no són al log (cal B4 Grid in MSG)",
    "A cor do locator marca só os locators que ainda não estão no log (requer B4 Grid in MSG)",
    "Culoarea locatorului marchează doar locatoarele care nu sunt încă în log (necesită B4 Grid in MSG)",
    "Lokatorfarven markerer kun lokatorer, der endnu ikke er i loggen (kræver B4 Grid in MSG)",
    "Kolor lokatora oznacza tylko lokatory, których jeszcze nie ma w logu (wymaga B4 Grid in MSG)",
    "La couleur du locator ne marque que les locators pas encore dans le log (nécessite B4 Grid in MSG)",
    "A cor do locator marca só os locators que ainda não estão no log (requer B4 Grid in MSG)",
    "Lokatorfargen markerer bare lokatorer som ennå ikke er i loggen (krever B4 Grid in MSG)",
    "Il colore del locatore segna solo i locatori non ancora presenti nel log (serve B4 Grid in MSG)",
    "Barva lokátoru označí jen lokátory, které ještě nejsou v logu (vyžaduje B4 Grid in MSG)")),
(C, "Choose Worked on other bands Color", T("Изберете цвят за работени на други ленти", "Выберите цвет для работавших на других диапазонах",
    "选择其他波段已通联的颜色", "選擇其他波段已通聯的顏色", "Elija el color de trabajados en otras bandas", "Trieu el color de treballats en altres bandes",
    "Escolha a cor de trabalhados noutras bandas", "Alegeți culoarea pentru lucrați pe alte benzi", "Vælg farve for kørt på andre bånd",
    "Wybierz kolor dla zrobionych na innych pasmach", "Choisir la couleur des contactés sur d'autres bandes", "Escolha a cor de trabalhados em outras bandas",
    "Velg farge for kjørt på andre bånd", "Scegli il colore dei collegati su altre bande", "Vyberte barvu pro spojení na jiných pásmech")),
(M, "MSK144 Noise Blanker Off", T("MSK144 Noise Blanker изключен", "MSK144 Noise Blanker выключен", "MSK144 噪声消隐关闭",
    "MSK144 雜訊消隱關閉", "MSK144 Noise Blanker apagado", "MSK144 Noise Blanker apagat", "MSK144 Noise Blanker desligado",
    "MSK144 Noise Blanker oprit", "MSK144 Noise Blanker fra", "MSK144 Noise Blanker wyłączony", "MSK144 Noise Blanker désactivé",
    "MSK144 Noise Blanker desligado", "MSK144 Noise Blanker av", "MSK144 Noise Blanker spento", "MSK144 Noise Blanker vypnut")),
(M, "MSK144 Noise Blanker (NR0V NB2)", T("MSK144 Noise Blanker (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)",
    "MSK144 噪声消隐 (NR0V NB2)", "MSK144 雜訊消隱 (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)",
    "MSK144 Noise Blanker (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)",
    "MSK144 Noise Blanker (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)",
    "MSK144 Noise Blanker (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)", "MSK144 Noise Blanker (NR0V NB2)")),
(M, "MSK144 Noise Blanker LPC (DL2FW)", T("MSK144 Noise Blanker LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)",
    "MSK144 噪声消隐 LPC (DL2FW)", "MSK144 雜訊消隱 LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)",
    "MSK144 Noise Blanker LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)",
    "MSK144 Noise Blanker LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)",
    "MSK144 Noise Blanker LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)", "MSK144 Noise Blanker LPC (DL2FW)")),
(M, "MSK144 Carrier Notch (ZAP)", T("MSK144 Режекция на носещи (ZAP)", "MSK144 Режекция несущих (ZAP)", "MSK144 载波陷波 (ZAP)",
    "MSK144 載波陷波 (ZAP)", "MSK144 Notch de portadoras (ZAP)", "MSK144 Notch de portadores (ZAP)", "MSK144 Notch de portadoras (ZAP)",
    "MSK144 Notch purtătoare (ZAP)", "MSK144 Bærebølge-notch (ZAP)", "MSK144 Notch nośnych (ZAP)", "MSK144 Notch des porteuses (ZAP)",
    "MSK144 Notch de portadoras (ZAP)", "MSK144 Bærebølge-notch (ZAP)", "MSK144 Notch portanti (ZAP)", "MSK144 Notch nosných (ZAP)")),
("HamlibRig", "no answer: Baud Rate must be the same as in the radio (MENU > SET > Connectors > CI-V), check also the COM port", T(
    "няма отговор: Baud Rate трябва да е същата като в радиото (MENU > SET > Connectors > CI-V), проверете и COM порта",
    "нет ответа: Baud Rate должна совпадать с радио (MENU > SET > Connectors > CI-V), проверьте и COM-порт",
    "无应答：Baud Rate 必须与电台相同（MENU > SET > Connectors > CI-V），并检查 COM 端口",
    "無應答：Baud Rate 必須與電台相同（MENU > SET > Connectors > CI-V），並檢查 COM 埠",
    "sin respuesta: Baud Rate debe ser la misma que en la radio (MENU > SET > Connectors > CI-V), compruebe también el puerto COM",
    "sense resposta: Baud Rate ha de ser la mateixa que a la ràdio (MENU > SET > Connectors > CI-V), comproveu també el port COM",
    "sem resposta: Baud Rate tem de ser igual à do rádio (MENU > SET > Connectors > CI-V), verifique também a porta COM",
    "niciun răspuns: Baud Rate trebuie să fie la fel ca în radio (MENU > SET > Connectors > CI-V), verificați și portul COM",
    "intet svar: Baud Rate skal være den samme som i radioen (MENU > SET > Connectors > CI-V), tjek også COM-porten",
    "brak odpowiedzi: Baud Rate musi być taka sama jak w radiu (MENU > SET > Connectors > CI-V), sprawdź też port COM",
    "pas de réponse : Baud Rate doit être la même que dans la radio (MENU > SET > Connectors > CI-V), vérifiez aussi le port COM",
    "sem resposta: Baud Rate deve ser a mesma do rádio (MENU > SET > Connectors > CI-V), verifique também a porta COM",
    "ikke svar: Baud Rate må være den samme som i radioen (MENU > SET > Connectors > CI-V), sjekk også COM-porten",
    "nessuna risposta: Baud Rate deve essere uguale a quella della radio (MENU > SET > Connectors > CI-V), controlla anche la porta COM",
    "žádná odpověď: Baud Rate musí být stejná jako v rádiu (MENU > SET > Connectors > CI-V), zkontrolujte i port COM")),
("HamlibRig", "the port does not exist or another program is using it", T(
    "портът не съществува или се използва от друга програма", "порт не существует или занят другой программой",
    "端口不存在或被其他程序占用", "埠不存在或被其他程式佔用", "el puerto no existe o lo usa otro programa",
    "el port no existeix o l'usa un altre programa", "a porta não existe ou está a ser usada por outro programa",
    "portul nu există sau îl folosește alt program", "porten findes ikke, eller et andet program bruger den",
    "port nie istnieje lub używa go inny program", "le port n'existe pas ou un autre programme l'utilise",
    "a porta não existe ou outro programa a está usando", "porten finnes ikke, eller et annet program bruker den",
    "la porta non esiste o la sta usando un altro programma", "port neexistuje nebo ho používá jiný program")),
("HamlibRig", "libusb-1.0.dll is missing in the hamlib folder: install MSHV-IC8TEM again", T(
    "libusb-1.0.dll липсва в папката hamlib: инсталирайте MSHV-IC8TEM отново",
    "в папке hamlib нет libusb-1.0.dll: установите MSHV-IC8TEM заново",
    "hamlib 文件夹中缺少 libusb-1.0.dll：请重新安装 MSHV-IC8TEM", "hamlib 資料夾中缺少 libusb-1.0.dll：請重新安裝 MSHV-IC8TEM",
    "falta libusb-1.0.dll en la carpeta hamlib: vuelva a instalar MSHV-IC8TEM",
    "falta libusb-1.0.dll a la carpeta hamlib: torneu a instal·lar MSHV-IC8TEM",
    "falta libusb-1.0.dll na pasta hamlib: instale novamente o MSHV-IC8TEM",
    "libusb-1.0.dll lipsește din dosarul hamlib: reinstalați MSHV-IC8TEM",
    "libusb-1.0.dll mangler i mappen hamlib: installer MSHV-IC8TEM igen",
    "brak libusb-1.0.dll w folderze hamlib: zainstaluj ponownie MSHV-IC8TEM",
    "libusb-1.0.dll manque dans le dossier hamlib : réinstallez MSHV-IC8TEM",
    "falta libusb-1.0.dll na pasta hamlib: instale o MSHV-IC8TEM novamente",
    "libusb-1.0.dll mangler i mappen hamlib: installer MSHV-IC8TEM på nytt",
    "manca libusb-1.0.dll nella cartella hamlib: reinstalla MSHV-IC8TEM",
    "ve složce hamlib chybí libusb-1.0.dll: nainstalujte MSHV-IC8TEM znovu")),
(M, "Dashed Line For Periods With No Decodes", T(
    "Пунктирна линия за периоди без декодирания", "Пунктирная линия для периодов без декодирования",
    "无解码周期显示虚线", "無解碼週期顯示虛線", "Línea discontinua para periodos sin decodificaciones",
    "Línia discontínua per als períodes sense descodificacions", "Linha tracejada para períodos sem descodificações",
    "Linie punctată pentru perioadele fără decodări", "Stiplet linje for perioder uden dekodninger",
    "Linia przerywana dla okresów bez dekodowań", "Ligne pointillée pour les périodes sans décodage",
    "Linha tracejada para períodos sem decodificações", "Stiplet linje for perioder uten dekodinger",
    "Linea tratteggiata per i periodi senza decodifiche", "Přerušovaná čára pro periody bez dekódování")),
(M, "Default Column Widths (drag the column borders to change them)", T(
    "Стандартна ширина на колоните (плъзнете границите на колоните, за да я промените)",
    "Ширина столбцов по умолчанию (чтобы изменить, перетащите границы столбцов)",
    "默认列宽（拖动列边界可更改）", "預設欄寬（拖動欄邊界可更改）",
    "Ancho de columnas predeterminado (arrastre los bordes de las columnas para cambiarlo)",
    "Amplada de columnes per defecte (arrossegueu les vores de les columnes per canviar-la)",
    "Largura das colunas predefinida (arraste os limites das colunas para a alterar)",
    "Lățimea implicită a coloanelor (trageți marginile coloanelor pentru a o schimba)",
    "Standard kolonnebredder (træk i kolonnekanterne for at ændre dem)",
    "Domyślna szerokość kolumn (przeciągnij krawędzie kolumn, aby ją zmienić)",
    "Largeur des colonnes par défaut (faites glisser les bords des colonnes pour la modifier)",
    "Largura padrão das colunas (arraste as bordas das colunas para alterar)",
    "Standard kolonnebredder (dra i kolonnekantene for å endre dem)",
    "Larghezza colonne predefinita (trascinate i bordi delle colonne per cambiarla)",
    "Výchozí šířka sloupců (pro změnu přetáhněte okraje sloupců)")),
# ---------------------------------------------------------------- v28 locator lookup, TX restart
(LS, "Decodes of the last %1 periods", T(
    "Декодирания от последните %1 периода", "Декодирования за последние %1 периодов", "最近 %1 个周期的解码", "最近 %1 個週期的解碼",
    "Decodificaciones de los últimos %1 periodos", "Descodificacions dels darrers %1 períodes", "Descodificações dos últimos %1 períodos",
    "Decodările din ultimele %1 perioade", "Dekodninger fra de sidste %1 perioder", "Dekodowania z ostatnich %1 okresów",
    "Décodages des %1 dernières périodes", "Decodificações dos últimos %1 períodos", "Dekodinger fra de siste %1 periodene",
    "Decodifiche degli ultimi %1 periodi", "Dekódování za posledních %1 period")),
(LS, "Online", T(
    "Онлайн", "Онлайн", "在线", "線上", "En línea", "En línia", "Online", "Online", "Online", "Online", "En ligne", "Online",
    "På nett", "Online", "Online")),
(LS, "MSHV database", T(
    "База данни на MSHV", "База данных MSHV", "MSHV 数据库", "MSHV 資料庫", "Base de datos de MSHV", "Base de dades de MSHV",
    "Base de dados do MSHV", "Baza de date MSHV", "MSHV-databasen", "Baza danych MSHV", "Base de données MSHV",
    "Banco de dados do MSHV", "MSHV-databasen", "Database di MSHV", "Databáze MSHV")),
(LS, "Locator of", T(
    "Локатор на", "Локатор", "定位", "定位", "Locator de", "Locator de", "Locator de", "Locatorul lui", "Lokator for", "Lokator",
    "Locator de", "Locator de", "Lokator for", "Locatore di", "Lokátor")),
(LS, "off", T(
    "изключено", "выкл.", "关闭", "關閉", "desactivado", "desactivat", "desativado", "oprit", "fra", "wyłączone", "désactivé",
    "desativado", "av", "disattivato", "vypnuto")),
(LS, "not asked", T(
    "не е питано", "не запрашивалось", "未查询", "未查詢", "no consultado", "no consultat", "não consultado", "neîntrebat",
    "ikke spurgt", "nie pytano", "non demandé", "não consultado", "ikke spurt", "non chiesto", "nedotázáno")),
(LS, "list not loaded", T(
    "списъкът не е зареден", "список не загружен", "列表未加载", "列表未載入", "lista no cargada", "llista no carregada",
    "lista não carregada", "listă neîncărcată", "listen er ikke indlæst", "lista nie załadowana", "liste non chargée",
    "lista não carregada", "listen er ikke lastet", "lista non caricata", "seznam nenačten")),
(LS, "Calls heard with a locator", T(
    "Чути позивни с локатор", "Услышанные позывные с локатором", "收到的带定位的呼号", "收到的帶定位的呼號",
    "Indicativos oídos con locator", "Indicatius sentits amb locator", "Indicativos ouvidos com locator",
    "Indicative auzite cu locator", "Kaldesignaler hørt med lokator", "Usłyszane znaki z lokatorem",
    "Indicatifs entendus avec locator", "Indicativos ouvidos com locator", "Kallesignaler hørt med lokator",
    "Nominativi ascoltati con locatore", "Slyšené značky s lokátorem")),
(LS, "Answers kept", T(
    "Запазени отговори", "Сохранённые ответы", "保存的答复", "保存的回覆", "Respuestas guardadas", "Respostes desades",
    "Respostas guardadas", "Răspunsuri păstrate", "Gemte svar", "Zapisane odpowiedzi", "Réponses conservées",
    "Respostas guardadas", "Lagrede svar", "Risposte conservate", "Uložené odpovědi")),
(LS, "asked since the start", T(
    "питани от стартирането", "запрошено с запуска", "启动以来的查询", "啟動以來的查詢", "consultas desde el inicio",
    "consultes des de l'inici", "consultas desde o início", "întrebări de la pornire", "spurgt siden start",
    "zapytań od uruchomienia", "demandes depuis le démarrage", "consultas desde o início", "spurt siden start",
    "richieste dall'avvio", "dotazů od spuštění")),
(LS, "Calls", T(
    "Позивни", "Позывные", "呼号", "呼號", "Indicativos", "Indicatius", "Indicativos", "Indicative", "Kaldesignaler", "Znaki",
    "Indicatifs", "Indicativos", "Kallesignaler", "Nominativi", "Značky")),
(LS, "List not loaded", T(
    "Списъкът не е зареден", "Список не загружен", "列表未加载", "列表未載入", "Lista no cargada", "Llista no carregada",
    "Lista não carregada", "Listă neîncărcată", "Listen er ikke indlæst", "Lista nie załadowana", "Liste non chargée",
    "Lista não carregada", "Listen er ikke lastet", "Lista non caricata", "Seznam nenačten")),
(LS, "downloaded", T(
    "изтеглен", "загружен", "下载于", "下載於", "descargada", "baixada", "transferida", "descărcată", "hentet", "pobrana",
    "téléchargée", "baixada", "lastet ned", "scaricata", "staženo")),
(LS, "downloading", T(
    "изтегляне", "загрузка", "正在下载", "正在下載", "descargando", "baixant", "a transferir", "se descarcă", "henter", "pobieranie",
    "téléchargement", "baixando", "laster ned", "download in corso", "stahování")),
(LS, "waiting to download", T(
    "чака изтегляне", "ожидает загрузки", "等待下载", "等待下載", "esperando la descarga", "esperant la baixada",
    "à espera de transferência", "așteaptă descărcarea", "venter på hentning", "czeka na pobranie",
    "en attente de téléchargement", "aguardando download", "venter på nedlasting", "in attesa di download", "čeká na stažení")),
(LS, "The downloaded file is not valid", T(
    "Изтегленият файл не е валиден", "Загруженный файл недействителен", "下载的文件无效", "下載的檔案無效",
    "El archivo descargado no es válido", "El fitxer baixat no és vàlid", "O ficheiro transferido não é válido",
    "Fișierul descărcat nu este valid", "Den hentede fil er ikke gyldig", "Pobrany plik jest nieprawidłowy",
    "Le fichier téléchargé n'est pas valide", "O arquivo baixado não é válido", "Den nedlastede filen er ikke gyldig",
    "Il file scaricato non è valido", "Stažený soubor není platný")),
(LS, "HTTPS is not available (no OpenSSL and no curl)", T(
    "HTTPS не е налично (няма OpenSSL и няма curl)", "HTTPS недоступен (нет OpenSSL и нет curl)", "HTTPS 不可用（没有 OpenSSL 也没有 curl）",
    "HTTPS 不可用（沒有 OpenSSL 也沒有 curl）", "HTTPS no disponible (sin OpenSSL ni curl)", "HTTPS no disponible (sense OpenSSL ni curl)",
    "HTTPS indisponível (sem OpenSSL nem curl)", "HTTPS indisponibil (fără OpenSSL și fără curl)",
    "HTTPS er ikke tilgængelig (ingen OpenSSL og ingen curl)", "HTTPS niedostępny (brak OpenSSL i curl)",
    "HTTPS indisponible (ni OpenSSL ni curl)", "HTTPS indisponível (sem OpenSSL e sem curl)",
    "HTTPS er ikke tilgjengelig (ingen OpenSSL og ingen curl)", "HTTPS non disponibile (né OpenSSL né curl)",
    "HTTPS není k dispozici (chybí OpenSSL i curl)")),
(LS, "no answer (timeout)", T(
    "няма отговор (изтекло време)", "нет ответа (тайм-аут)", "无应答（超时）", "無回應（逾時）", "sin respuesta (tiempo agotado)",
    "sense resposta (temps esgotat)", "sem resposta (tempo esgotado)", "niciun răspuns (timp expirat)", "intet svar (timeout)",
    "brak odpowiedzi (przekroczony czas)", "pas de réponse (délai dépassé)", "sem resposta (tempo esgotado)",
    "ikke svar (tidsavbrudd)", "nessuna risposta (tempo scaduto)", "žádná odpověď (vypršel čas)")),
(LS, "Download failed", T(
    "Изтеглянето не успя", "Загрузка не удалась", "下载失败", "下載失敗", "La descarga falló", "La baixada ha fallat",
    "A transferência falhou", "Descărcarea a eșuat", "Hentning mislykkedes", "Pobieranie nie powiodło się",
    "Échec du téléchargement", "Falha no download", "Nedlastingen mislyktes", "Download non riuscito", "Stahování selhalo")),
(LS, "empty answer", T(
    "празен отговор", "пустой ответ", "空答复", "空回覆", "respuesta vacía", "resposta buida", "resposta vazia", "răspuns gol",
    "tomt svar", "pusta odpowiedź", "réponse vide", "resposta vazia", "tomt svar", "risposta vuota", "prázdná odpověď")),
(LS, "Cannot write", T(
    "Не може да се запише", "Невозможно записать", "无法写入", "無法寫入", "No se puede escribir", "No es pot escriure",
    "Não é possível escrever", "Nu se poate scrie", "Kan ikke skrive", "Nie można zapisać", "Impossible d'écrire",
    "Não é possível gravar", "Kan ikke skrive", "Impossibile scrivere", "Nelze zapsat")),
(LS, "Online lookup failed", T(
    "Онлайн търсенето не успя", "Онлайн-поиск не удался", "在线查询失败", "線上查詢失敗", "La consulta en línea falló",
    "La consulta en línia ha fallat", "A consulta online falhou", "Căutarea online a eșuat", "Online-opslag mislykkedes",
    "Wyszukiwanie online nie powiodło się", "Échec de la recherche en ligne", "Falha na consulta online",
    "Oppslag på nett mislyktes", "Ricerca online non riuscita", "Online vyhledání selhalo")),
(LW, "Locator lookup when the call is not in the MSHV database", T(
    "Търсене на локатор, когато позивната не е в базата данни на MSHV", "Поиск локатора, когда позывного нет в базе данных MSHV",
    "呼号不在 MSHV 数据库中时查找定位", "呼號不在 MSHV 資料庫中時查找定位",
    "Búsqueda del locator cuando el indicativo no está en la base de datos de MSHV",
    "Cerca del locator quan l'indicatiu no és a la base de dades de MSHV",
    "Procura do locator quando o indicativo não está na base de dados do MSHV",
    "Căutarea locatorului când indicativul nu este în baza de date MSHV",
    "Opslag af lokator, når kaldesignalet ikke er i MSHV-databasen", "Wyszukiwanie lokatora, gdy znaku nie ma w bazie danych MSHV",
    "Recherche du locator quand l'indicatif n'est pas dans la base de données MSHV",
    "Busca do locator quando o indicativo não está no banco de dados do MSHV",
    "Oppslag av lokator når kallesignalet ikke er i MSHV-databasen",
    "Ricerca del locatore quando il nominativo non è nel database di MSHV", "Vyhledání lokátoru, když značka není v databázi MSHV")),
(LW, "When the call in TO RADIO has no locator in the clicked message and in the MSHV database, MSHV looks in these sources, in this order. The label next to LOCATOR shows where the locator comes from (hold the mouse on it to see all the sources). ADD saves it in the MSHV database.", T(
    "Когато за позивната в ЗА РАДИО няма локатор нито в щракнатото съобщение, нито в базата данни на MSHV, MSHV търси в тези източници в този ред. Етикетът до ЛОКАТОР показва откъде идва локаторът (задръжте мишката върху него, за да видите всички източници). ДОБ го записва в базата данни на MSHV.",
    "Если для позывного в поле «Позывной» нет локатора ни в выбранном сообщении, ни в базе данных MSHV, MSHV ищет его в этих источниках в указанном порядке. Метка рядом с полем «Локатор» показывает, откуда взят локатор (наведите на неё мышь, чтобы увидеть все источники). ADD сохраняет его в базе данных MSHV.",
    "当呼号框中的呼号在所点击的消息和 MSHV 数据库中都没有定位时，MSHV 按此顺序在这些来源中查找。定位旁边的标签显示定位的来源（将鼠标停在上面可查看所有来源）。添加 将其保存到 MSHV 数据库。",
    "當呼號框中的呼號在所點擊的訊息和 MSHV 資料庫中都沒有定位時，MSHV 按此順序在這些來源中查找。定位旁邊的標籤顯示定位的來源（將滑鼠停在上面可查看所有來源）。新增 將其儲存到 MSHV 資料庫。",
    "Cuando el indicativo de A RADIO no tiene locator ni en el mensaje pulsado ni en la base de datos de MSHV, MSHV lo busca en estas fuentes, en este orden. La etiqueta junto a LOCATOR indica de dónde viene el locator (mantenga el ratón encima para ver todas las fuentes). ADD lo guarda en la base de datos de MSHV.",
    "Quan l'indicatiu d'A RÀDIO no té locator ni al missatge clicat ni a la base de dades de MSHV, MSHV el cerca en aquestes fonts, en aquest ordre. L'etiqueta al costat de LOCATOR indica d'on ve el locator (manteniu el ratolí a sobre per veure totes les fonts). AFEGIR el desa a la base de dades de MSHV.",
    "Quando o indicativo em ESTAÇÃO não tem locator nem na mensagem clicada nem na base de dados do MSHV, o MSHV procura nestas fontes, por esta ordem. A etiqueta junto a LOCATOR mostra de onde vem o locator (mantenha o rato por cima para ver todas as fontes). ADI guarda-o na base de dados do MSHV.",
    "Când indicativul din Catre RADIO nu are locator nici în mesajul pe care ați dat clic, nici în baza de date MSHV, MSHV îl caută în aceste surse, în această ordine. Eticheta de lângă Locatorul arată de unde vine locatorul (țineți mouse-ul deasupra pentru a vedea toate sursele). Adauga îl salvează în baza de date MSHV.",
    "Når kaldesignalet i TIL RADIO ikke har en lokator i den klikkede meddelelse eller i MSHV-databasen, søger MSHV i disse kilder i denne rækkefølge. Etiketten ved LOCATOR viser, hvor lokatoren kommer fra (hold musen over den for at se alle kilder). ADD gemmer den i MSHV-databasen.",
    "Gdy dla znaku w polu ZNAK nie ma lokatora ani w klikniętej wiadomości, ani w bazie danych MSHV, MSHV szuka go w tych źródłach, w tej kolejności. Etykieta obok LOKATOR pokazuje, skąd pochodzi lokator (przytrzymaj nad nią mysz, aby zobaczyć wszystkie źródła). DODAJ zapisuje go w bazie danych MSHV.",
    "Quand l'indicatif de Vers la RADIO n'a de locator ni dans le message cliqué ni dans la base de données MSHV, MSHV le cherche dans ces sources, dans cet ordre. L'étiquette à côté de Locator indique d'où vient le locator (laissez la souris dessus pour voir toutes les sources). AJOUT l'enregistre dans la base de données MSHV.",
    "Quando o indicativo em ESTAÇÃO não tem locator nem na mensagem clicada nem no banco de dados do MSHV, o MSHV procura nestas fontes, nesta ordem. O rótulo ao lado de Locator mostra de onde vem o locator (mantenha o mouse sobre ele para ver todas as fontes). ADIC o grava no banco de dados do MSHV.",
    "Når kallesignalet i TIL RADIO ikke har lokator i den klikkede meldingen eller i MSHV-databasen, søker MSHV i disse kildene i denne rekkefølgen. Etiketten ved LOKATOR viser hvor lokatoren kommer fra (hold musen over den for å se alle kildene). LEGG TIL lagrer den i MSHV-databasen.",
    "Quando per il nominativo in TO RADIO il locatore non c'è né nel messaggio cliccato né nel database di MSHV, MSHV lo cerca in queste fonti, in quest'ordine. L'etichetta accanto a LOCATOR indica da dove viene il locatore (tieni il mouse sopra per vedere tutte le fonti). ADD lo salva nel database di MSHV.",
    "Když pro značku v poli Do rádia není lokátor ve zprávě, na kterou jste klikli, ani v databázi MSHV, MSHV ho hledá v těchto zdrojích v tomto pořadí. Popisek vedle LOKÁTOR ukazuje, odkud lokátor pochází (podržte na něm myš a uvidíte všechny zdroje). Přidat ho uloží do databáze MSHV.")),
(LW, "The online lookup sends the call to api.g7vrd.co.uk only when no other source has the locator; the answers are kept for 30 days.", T(
    "Онлайн търсенето изпраща позивната до api.g7vrd.co.uk само когато никой друг източник няма локатора; отговорите се пазят 30 дни.",
    "Онлайн-поиск отправляет позывной на api.g7vrd.co.uk, только если ни один другой источник не знает локатор; ответы хранятся 30 дней.",
    "仅当其他来源都没有定位时，在线查询才会把呼号发送到 api.g7vrd.co.uk；答复保存 30 天。",
    "僅當其他來源都沒有定位時，線上查詢才會把呼號傳送到 api.g7vrd.co.uk；回覆保存 30 天。",
    "La consulta en línea envía el indicativo a api.g7vrd.co.uk solo cuando ninguna otra fuente tiene el locator; las respuestas se guardan 30 días.",
    "La consulta en línia envia l'indicatiu a api.g7vrd.co.uk només quan cap altra font no té el locator; les respostes es desen 30 dies.",
    "A consulta online envia o indicativo para api.g7vrd.co.uk só quando nenhuma outra fonte tem o locator; as respostas são guardadas durante 30 dias.",
    "Căutarea online trimite indicativul către api.g7vrd.co.uk doar când nicio altă sursă nu are locatorul; răspunsurile se păstrează 30 de zile.",
    "Online-opslaget sender kaldesignalet til api.g7vrd.co.uk kun når ingen anden kilde har lokatoren; svarene gemmes i 30 dage.",
    "Wyszukiwanie online wysyła znak do api.g7vrd.co.uk tylko wtedy, gdy żadne inne źródło nie ma lokatora; odpowiedzi są przechowywane 30 dni.",
    "La recherche en ligne envoie l'indicatif à api.g7vrd.co.uk seulement quand aucune autre source n'a le locator ; les réponses sont gardées 30 jours.",
    "A consulta online envia o indicativo para api.g7vrd.co.uk somente quando nenhuma outra fonte tem o locator; as respostas são guardadas por 30 dias.",
    "Oppslaget på nett sender kallesignalet til api.g7vrd.co.uk bare når ingen annen kilde har lokatoren; svarene lagres i 30 dager.",
    "La ricerca online invia il nominativo ad api.g7vrd.co.uk solo quando nessun'altra fonte ha il locatore; le risposte sono conservate per 30 giorni.",
    "Online vyhledání posílá značku na api.g7vrd.co.uk jen tehdy, když žádný jiný zdroj lokátor nemá; odpovědi se uchovávají 30 dní.")),
(LW, "Download the lists and update them every %1 days", T(
    "Изтегляй списъците и ги обновявай на всеки %1 дни", "Загружать списки и обновлять их каждые %1 дней", "下载列表并每 %1 天更新",
    "下載列表並每 %1 天更新", "Descargar las listas y actualizarlas cada %1 días", "Baixar les llistes i actualitzar-les cada %1 dies",
    "Transferir as listas e atualizá-las a cada %1 dias", "Descarcă listele și actualizează-le la fiecare %1 zile",
    "Hent listerne og opdater dem hver %1. dag", "Pobieraj listy i aktualizuj je co %1 dni",
    "Télécharger les listes et les mettre à jour tous les %1 jours", "Baixar as listas e atualizá-las a cada %1 dias",
    "Last ned listene og oppdater dem hver %1. dag", "Scarica le liste e aggiornale ogni %1 giorni",
    "Stahovat seznamy a aktualizovat je každých %1 dní")),
(LW, "Update Now", T(
    "Обнови сега", "Обновить сейчас", "立即更新", "立即更新", "Actualizar ahora", "Actualitza ara", "Atualizar agora", "Actualizează acum",
    "Opdater nu", "Aktualizuj teraz", "Mettre à jour", "Atualizar agora", "Oppdater nå", "Aggiorna ora", "Aktualizovat nyní")),
(LW, "Sources", T(
    "Източници", "Источники", "来源", "來源", "Fuentes", "Fonts", "Fontes", "Surse", "Kilder", "Źródła", "Sources", "Fontes", "Kilder",
    "Fonti", "Zdroje")),
(M, "TO RADIO Call Decoded Again Sets Auto Is On", T(
    "Позивната в ЗА РАДИО, декодирана отново, включва Автото",
    "Повторное декодирование позывного из поля «Позывной» включает AUTO",
    "再次解码到呼号框中的呼号时自动呼叫", "再次解碼到呼號框中的呼號時自動呼叫",
    "Indicativo de A RADIO decodificado de nuevo: Auto está activado",
    "Indicatiu d'A RÀDIO descodificat de nou: Auto està activat",
    "Indicativo em ESTAÇÃO descodificado de novo ativa a Auto-Resposta",
    "Indicativul din Catre RADIO decodat din nou seteaza auto Pornit",
    "Call i TIL RADIO dekodet igen sætter Auto til On",
    "Ponowne zdekodowanie znaku z pola ZNAK włącza tryb Automatyczny",
    "Indicatif de Vers la RADIO décodé à nouveau : AUTO ON",
    "Indicativo em ESTAÇÃO decodificado de novo ativa AUTO ON",
    "Kallesignal i TIL RADIO dekodet igjen setter Auto på",
    "Il nominativo in TO RADIO decodificato di nuovo attiva AUTO",
    "Opětovné dekódování značky z pole Do rádia zapne AUTO")),
# IC8TEM v32: calls that heard me (PSKReporter)
(C, "Underline calls that heard me (PSKReporter)", T(
    "Подчертай позивните, които са ме чули (PSKReporter)", "Подчёркивать позывные, которые меня приняли (PSKReporter)",
    "为收到我的呼号加下划线（PSKReporter）", "為收到我的呼號加底線（PSKReporter）",
    "Subrayar los indicativos que me han oído (PSKReporter)", "Subratlla els indicatius que m'han sentit (PSKReporter)",
    "Sublinhar os indicativos que me ouviram (PSKReporter)", "Subliniază indicativele care m-au auzit (PSKReporter)",
    "Understreg kaldesignaler der har hørt mig (PSKReporter)", "Podkreśl znaki stacji, które mnie słyszały (PSKReporter)",
    "Souligner les indicatifs qui m'ont entendu (PSKReporter)", "Sublinhar os indicativos que me ouviram (PSKReporter)",
    "Understrek kallesignaler som har hørt meg (PSKReporter)", "Sottolinea i nominativi che mi hanno ricevuto (PSKReporter)",
    "Podtrhnout značky stanic, které mě slyšely (PSKReporter)")),
(C, "Stations that received you in the last 30 minutes on this band, according to PSKReporter (asked every 5 minutes while you transmit)", T(
    "Станции, които са ви приели през последните 30 минути на тази лента, според PSKReporter (запитване на всеки 5 минути, докато предавате)",
    "Станции, принявшие вас за последние 30 минут на этом диапазоне, по данным PSKReporter (запрос каждые 5 минут, пока вы передаёте)",
    "根据 PSKReporter，最近 30 分钟内在此波段收到你的电台（发射期间每 5 分钟查询一次）",
    "根據 PSKReporter，最近 30 分鐘內在此波段收到你的電台（發射期間每 5 分鐘查詢一次）",
    "Estaciones que le han recibido en los últimos 30 minutos en esta banda, según PSKReporter (consulta cada 5 minutos mientras transmite)",
    "Estacions que us han rebut en els darrers 30 minuts en aquesta banda, segons PSKReporter (consulta cada 5 minuts mentre transmeteu)",
    "Estações que o receberam nos últimos 30 minutos nesta banda, segundo o PSKReporter (consulta a cada 5 minutos enquanto transmite)",
    "Stațiile care v-au recepționat în ultimele 30 de minute pe această bandă, conform PSKReporter (interogare la fiecare 5 minute cât timp emiteți)",
    "Stationer der har modtaget dig de sidste 30 minutter på dette bånd, ifølge PSKReporter (spørges hvert 5. minut mens du sender)",
    "Stacje, które odebrały Cię w ciągu ostatnich 30 minut na tym paśmie, według PSKReporter (zapytanie co 5 minut podczas nadawania)",
    "Stations qui vous ont reçu ces 30 dernières minutes sur cette bande, selon PSKReporter (interrogé toutes les 5 minutes pendant l'émission)",
    "Estações que receberam você nos últimos 30 minutos nesta banda, segundo o PSKReporter (consulta a cada 5 minutos enquanto você transmite)",
    "Stasjoner som har mottatt deg de siste 30 minuttene på dette båndet, ifølge PSKReporter (spørres hvert 5. minutt mens du sender)",
    "Stazioni che ti hanno ricevuto negli ultimi 30 minuti su questa banda, secondo PSKReporter (interrogato ogni 5 minuti mentre trasmetti)",
    "Stanice, které vás přijaly za posledních 30 minut na tomto pásmu, podle PSKReporter (dotaz každých 5 minut během vysílání)")),
(C, "Choose Heard me Color", T(
    "Изберете цвят за чулите ме", "Выберите цвет для принявших меня", "选择收到我的颜色", "選擇收到我的顏色",
    "Elija el color de los que me han oído", "Trieu el color dels que m'han sentit", "Escolha a cor dos que me ouviram",
    "Alegeți culoarea pentru cei care m-au auzit", "Vælg farve for dem der har hørt mig", "Wybierz kolor dla stacji, które mnie słyszały",
    "Choisir la couleur de ceux qui m'ont entendu", "Escolha a cor dos que me ouviram", "Velg farge for dem som har hørt meg",
    "Scegli il colore di chi mi ha ricevuto", "Vyberte barvu pro ty, kdo mě slyšeli")),
(H, "PSKReporter: your call is not set (Options > Macros)", T(
    "PSKReporter: позивната ви не е зададена (Опции > Макроси)", "PSKReporter: ваш позывной не задан (Опции > Макросы)",
    "PSKReporter：未设置你的呼号（选项 > 自定义文字）", "PSKReporter：未設定你的呼號（選項 > 自定義文字）",
    "PSKReporter: su indicativo no está configurado (Opciones > Macros)", "PSKReporter: el vostre indicatiu no està configurat (Opcions > Macros)",
    "PSKReporter: o seu indicativo não está definido (Configurações > Macros)", "PSKReporter: indicativul dvs. nu este setat (Optiuni > Mesaje)",
    "PSKReporter: dit kaldesignal er ikke indstillet (Options > Macros)", "PSKReporter: Twój znak nie jest ustawiony (Ustawienia > Makra)",
    "PSKReporter : votre indicatif n'est pas défini (Options > Macros)", "PSKReporter: seu indicativo não está definido (Opções > Macros)",
    "PSKReporter: kallesignalet ditt er ikke satt (Opsjoner > Makroer)", "PSKReporter: il tuo nominativo non è impostato (Opzioni > Macro)",
    "PSKReporter: vaše značka není nastavena (Možnosti > Makra)")),
(H, "PSKReporter: error %1", T(
    "PSKReporter: грешка %1", "PSKReporter: ошибка %1", "PSKReporter：错误 %1", "PSKReporter：錯誤 %1", "PSKReporter: error %1",
    "PSKReporter: error %1", "PSKReporter: erro %1", "PSKReporter: eroare %1", "PSKReporter: fejl %1", "PSKReporter: błąd %1",
    "PSKReporter : erreur %1", "PSKReporter: erro %1", "PSKReporter: feil %1", "PSKReporter: errore %1", "PSKReporter: chyba %1")),
(H, "PSKReporter: first request about one minute after the start, then every 5 minutes while you transmit", T(
    "PSKReporter: първа заявка около минута след стартиране, после на всеки 5 минути, докато предавате",
    "PSKReporter: первый запрос примерно через минуту после запуска, затем каждые 5 минут, пока вы передаёте",
    "PSKReporter：启动约一分钟后首次查询，之后在发射期间每 5 分钟查询一次",
    "PSKReporter：啟動約一分鐘後首次查詢，之後在發射期間每 5 分鐘查詢一次",
    "PSKReporter: primera consulta un minuto después del inicio, luego cada 5 minutos mientras transmite",
    "PSKReporter: primera consulta un minut després de l'inici, després cada 5 minuts mentre transmeteu",
    "PSKReporter: primeira consulta cerca de um minuto após o arranque, depois a cada 5 minutos enquanto transmite",
    "PSKReporter: prima interogare la aproximativ un minut după pornire, apoi la fiecare 5 minute cât timp emiteți",
    "PSKReporter: første forespørgsel ca. et minut efter start, derefter hvert 5. minut mens du sender",
    "PSKReporter: pierwsze zapytanie około minuty po starcie, potem co 5 minut podczas nadawania",
    "PSKReporter : première requête environ une minute après le démarrage, puis toutes les 5 minutes pendant l'émission",
    "PSKReporter: primeira consulta cerca de um minuto após o início, depois a cada 5 minutos enquanto você transmite",
    "PSKReporter: første forespørsel ca. ett minutt etter start, deretter hvert 5. minutt mens du sender",
    "PSKReporter: prima richiesta circa un minuto dopo l'avvio, poi ogni 5 minuti mentre trasmetti",
    "PSKReporter: první dotaz asi minutu po spuštění, potom každých 5 minut během vysílání")),
(H, "Stations that heard you on %2: %1 (PSKReporter, %3 UTC)", T(
    "Станции, които са ви чули на %2: %1 (PSKReporter, %3 UTC)", "Станции, принявшие вас на %2: %1 (PSKReporter, %3 UTC)",
    "在 %2 收到你的电台：%1（PSKReporter，%3 UTC）", "在 %2 收到你的電台：%1（PSKReporter，%3 UTC）",
    "Estaciones que le han oído en %2: %1 (PSKReporter, %3 UTC)", "Estacions que us han sentit a %2: %1 (PSKReporter, %3 UTC)",
    "Estações que o ouviram em %2: %1 (PSKReporter, %3 UTC)", "Stații care v-au auzit pe %2: %1 (PSKReporter, %3 UTC)",
    "Stationer der har hørt dig på %2: %1 (PSKReporter, %3 UTC)", "Stacje, które Cię słyszały na %2: %1 (PSKReporter, %3 UTC)",
    "Stations qui vous ont entendu sur %2 : %1 (PSKReporter, %3 UTC)", "Estações que ouviram você em %2: %1 (PSKReporter, %3 UTC)",
    "Stasjoner som har hørt deg på %2: %1 (PSKReporter, %3 UTC)", "Stazioni che ti hanno ricevuto in %2: %1 (PSKReporter, %3 UTC)",
    "Stanice, které vás slyšely na %2: %1 (PSKReporter, %3 UTC)")),
(H, "HTTPS is not available (no OpenSSL and no curl)", T(
    "HTTPS не е налично (няма OpenSSL и няма curl)", "HTTPS недоступен (нет OpenSSL и нет curl)", "HTTPS 不可用（没有 OpenSSL 也没有 curl）",
    "HTTPS 不可用（沒有 OpenSSL 也沒有 curl）", "HTTPS no disponible (sin OpenSSL ni curl)", "HTTPS no disponible (sense OpenSSL ni curl)",
    "HTTPS indisponível (sem OpenSSL nem curl)", "HTTPS indisponibil (fără OpenSSL și fără curl)",
    "HTTPS er ikke tilgængelig (ingen OpenSSL og ingen curl)", "HTTPS niedostępny (brak OpenSSL i curl)",
    "HTTPS indisponible (ni OpenSSL ni curl)", "HTTPS indisponível (sem OpenSSL e sem curl)",
    "HTTPS er ikke tilgjengelig (ingen OpenSSL og ingen curl)", "HTTPS non disponibile (né OpenSSL né curl)",
    "HTTPS není k dispozici (chybí OpenSSL i curl)")),
(H, "no answer", T(
    "няма отговор", "нет ответа", "无应答", "無回應", "sin respuesta", "sense resposta", "sem resposta", "niciun răspuns",
    "intet svar", "brak odpowiedzi", "pas de réponse", "sem resposta", "ikke svar", "nessuna risposta", "žádná odpověď")),
# IC8TEM v34: Q65 Pileup (WSJT-X 2.7 / 3.2)
(PW, "Q65 Pileup - Callers", T(
    "Q65 Pileup - викащи станции", "Q65 Pileup - вызывающие станции", "Q65 Pileup - 呼叫者", "Q65 Pileup - 呼叫者",
    "Q65 Pileup - Llamantes", "Q65 Pileup - Estacions que criden", "Q65 Pileup - Chamadores", "Q65 Pileup - Stații care cheamă",
    "Q65 Pileup - Kaldende", "Q65 Pileup - Wołający", "Q65 Pileup - Appelants", "Q65 Pileup - Chamadores",
    "Q65 Pileup - Anropere", "Q65 Pileup - Chiamanti", "Q65 Pileup - Volající")),
(PW, "Freq", T("Чест.", "Част.", "频率", "頻率", "Frec.", "Freq.", "Freq.", "Frecv.", "Frekv.", "Częst.", "Fréq.", "Freq.", "Frekv.", "Freq", "Frekv.")),
(PW, "Call", T("Позивна", "Позывной", "呼号", "呼號", "Indicativo", "Indicatiu", "Indicativo", "Indicativ", "Call", "Znak", "Indicatif", "Indicativo", "Call", "Nominativo", "Značka")),
(PW, "Grid", T("Локатор", "Локатор", "网格", "網格", "Locator", "Locator", "Loc", "Locator", "Locator", "Lokator", "Locator", "Locator", "Lokator", "Locatore", "Lokátor")),
(PW, "El", T("Елев.", "Возв.", "仰角", "仰角", "Elev.", "Elev.", "Elev.", "Elev.", "Elev.", "Elew.", "Élév.", "Elev.", "Elev.", "El", "Elev.")),
(PW, "Age (h)", T("Преди (ч)", "Давность (ч)", "时长（小时）", "時長（小時）", "Hace (h)", "Fa (h)", "Há (h)", "Vechime (h)", "Alder (t)", "Wiek (h)", "Âge (h)", "Há (h)", "Alder (t)", "Età (h)", "Stáří (h)")),
(PW, "Audio frequency of the last decode (Hz)", T(
    "Аудио честота на последното декодиране (Hz)", "Звуковая частота последнего декодирования (Гц)", "最后一次解码的音频频率（Hz）",
    "最後一次解碼的音頻頻率（Hz）", "Frecuencia de audio de la última decodificación (Hz)", "Freqüència d'àudio de l'última descodificació (Hz)",
    "Frequência de áudio da última descodificação (Hz)", "Frecvența audio a ultimei decodări (Hz)", "Lydfrekvens for sidste afkodning (Hz)",
    "Częstotliwość audio ostatniego dekodowania (Hz)", "Fréquence audio du dernier décodage (Hz)", "Frequência de áudio da última decodificação (Hz)",
    "Lydfrekvens for siste dekoding (Hz)", "Frequenza audio dell'ultima decodifica (Hz)", "Zvuková frekvence posledního dekódování (Hz)")),
(PW, "Moon elevation at the caller's locator (degrees)", T(
    "Елевация на Луната в локатора на викащия (градуси)", "Высота Луны в локаторе вызывающего (градусы)", "呼叫者网格处的月亮仰角（度）",
    "呼叫者網格處的月亮仰角（度）", "Elevación de la Luna en el locator del llamante (grados)", "Elevació de la Lluna al locator de qui crida (graus)",
    "Elevação da Lua no locator do chamador (graus)", "Elevația Lunii la locatorul celui care cheamă (grade)", "Månens højde ved den kaldendes locator (grader)",
    "Wysokość Księżyca w lokatorze wołającego (stopnie)", "Élévation de la Lune au locator de l'appelant (degrés)", "Elevação da Lua no locator do chamador (graus)",
    "Månens høyde ved anroperens lokator (grader)", "Elevazione della Luna nel locatore del chiamante (gradi)", "Výška Měsíce v lokátoru volajícího (stupně)")),
(PW, "Hours since the last decode", T(
    "Часове от последното декодиране", "Часы с последнего декодирования", "距最后一次解码的小时数", "距最後一次解碼的小時數",
    "Horas desde la última decodificación", "Hores des de l'última descodificació", "Horas desde a última descodificação",
    "Ore de la ultima decodare", "Timer siden sidste afkodning", "Godziny od ostatniego dekodowania", "Heures depuis le dernier décodage",
    "Horas desde a última decodificação", "Timer siden siste dekoding", "Ore dall'ultima decodifica", "Hodiny od posledního dekódování")),
(PW, "# = the caller copied our last transmission", T(
    "# = викащият е приел последното ни предаване", "# = вызывающий принял нашу последнюю передачу", "# = 呼叫者已收到我们上一次的发射",
    "# = 呼叫者已收到我們上一次的發射", "# = el llamante copió nuestra última transmisión", "# = qui crida ha copiat la nostra última transmissió",
    "# = o chamador copiou a nossa última transmissão", "# = cel care cheamă a recepționat ultima noastră emisie", "# = den kaldende har modtaget vores sidste udsendelse",
    "# = wołający odebrał naszą ostatnią transmisję", "# = l'appelant a copié notre dernière émission", "# = o chamador copiou nossa última transmissão",
    "# = anroperen har mottatt vår siste sending", "# = il chiamante ha ricevuto la nostra ultima trasmissione", "# = volající přijal naše poslední vysílání")),
(PW, "Refresh", T("Обнови", "Обновить", "刷新", "重新整理", "Actualizar", "Actualitza", "Atualizar", "Reîmprospătare", "Opdater", "Odśwież", "Actualiser", "Atualizar", "Oppdater", "Aggiorna", "Obnovit")),
(PW, "Erase list", T("Изтрий списъка", "Очистить список", "清除列表", "清除列表", "Borrar lista", "Esborra la llista", "Apagar lista", "Șterge lista", "Slet listen", "Wyczyść listę", "Effacer la liste", "Apagar lista", "Slett listen", "Cancella elenco", "Smazat seznam")),
(PW, "Click: answer with Tx3 (R + locator). Ctrl+click: remove the caller.", T(
    "Щракване: отговор с Tx3 (R + локатор). Ctrl+щракване: премахва викащия.", "Щелчок: ответ Tx3 (R + локатор). Ctrl+щелчок: удалить вызывающего.",
    "单击：用 Tx3 回答（R + 网格）。Ctrl+单击：删除该呼叫者。", "單擊：用 Tx3 回答（R + 網格）。Ctrl+單擊：刪除該呼叫者。",
    "Clic: responder con Tx3 (R + locator). Ctrl+clic: quitar el llamante.", "Clic: respon amb Tx3 (R + locator). Ctrl+clic: treu qui crida.",
    "Clique: responder com Tx3 (R + locator). Ctrl+clique: remover o chamador.", "Clic: răspunde cu Tx3 (R + locator). Ctrl+clic: elimină pe cel care cheamă.",
    "Klik: svar med Tx3 (R + locator). Ctrl+klik: fjern den kaldende.", "Kliknięcie: odpowiedź Tx3 (R + lokator). Ctrl+kliknięcie: usuń wołającego.",
    "Clic : répondre avec Tx3 (R + locator). Ctrl+clic : retirer l'appelant.", "Clique: responder com Tx3 (R + locator). Ctrl+clique: remover o chamador.",
    "Klikk: svar med Tx3 (R + lokator). Ctrl+klikk: fjern anroperen.", "Clic: risponde con Tx3 (R + locatore). Ctrl+clic: toglie il chiamante.",
    "Klik: odpověď Tx3 (R + lokátor). Ctrl+klik: odebrat volajícího.")),
(PW, "Up to 40 callers, kept 24 hours; removed when their Moon is more than 5 degrees below the horizon or when the QSO is logged.", T(
    "До 40 викащи, пазят се 24 часа; премахват се, когато Луната им е повече от 5 градуса под хоризонта или когато QSO-то е записано в дневника.",
    "До 40 вызывающих, хранятся 24 часа; удаляются, когда их Луна более чем на 5 градусов ниже горизонта или когда QSO записано в журнал.",
    "最多 40 个呼叫者，保留 24 小时；当其月亮低于地平线 5 度以上或 QSO 已记录时删除。",
    "最多 40 個呼叫者，保留 24 小時；當其月亮低於地平線 5 度以上或 QSO 已記錄時刪除。",
    "Hasta 40 llamantes, se guardan 24 horas; se quitan cuando su Luna está más de 5 grados bajo el horizonte o cuando el QSO se registra.",
    "Fins a 40 estacions, es guarden 24 hores; es treuen quan la seva Lluna és més de 5 graus sota l'horitzó o quan el QSO es registra.",
    "Até 40 chamadores, guardados 24 horas; removidos quando a sua Lua está mais de 5 graus abaixo do horizonte ou quando o QSO é registado.",
    "Până la 40 de stații, păstrate 24 de ore; eliminate când Luna lor este cu peste 5 grade sub orizont sau când QSO-ul este trecut în log.",
    "Op til 40 kaldende, gemmes i 24 timer; fjernes når deres Måne er mere end 5 grader under horisonten, eller når QSO'en er logget.",
    "Do 40 wołających, przechowywani 24 godziny; usuwani, gdy ich Księżyc jest ponad 5 stopni pod horyzontem lub gdy QSO zostanie zapisane w logu.",
    "Jusqu'à 40 appelants, gardés 24 heures ; retirés quand leur Lune est à plus de 5 degrés sous l'horizon ou quand le QSO est enregistré.",
    "Até 40 chamadores, mantidos 24 horas; removidos quando a Lua deles está mais de 5 graus abaixo do horizonte ou quando o QSO é registrado.",
    "Opptil 40 anropere, lagres i 24 timer; fjernes når Månen deres er mer enn 5 grader under horisonten, eller når QSO-en er logget.",
    "Fino a 40 chiamanti, tenuti 24 ore; tolti quando la loro Luna è più di 5 gradi sotto l'orizzonte o quando il QSO è registrato nel log.",
    "Až 40 volajících, uchovávají se 24 hodin; odebírají se, když je jejich Měsíc více než 5 stupňů pod obzorem nebo když je QSO zapsáno do deníku.")),
(PW, "Up to 40 callers, kept 24 hours, used for a priori decoding in the activities with locator exchange.", T(
    "До 40 викащи, пазят се 24 часа, използват се за априорно декодиране в дейностите с размяна на локатори.",
    "До 40 вызывающих, хранятся 24 часа, используются для априорного декодирования в активностях с обменом локаторами.",
    "最多 40 个呼叫者，保留 24 小时，用于交换网格的活动中的先验解码。",
    "最多 40 個呼叫者，保留 24 小時，用於交換網格的活動中的先驗解碼。",
    "Hasta 40 llamantes, se guardan 24 horas, se usan para la decodificación a priori en las actividades con intercambio de locator.",
    "Fins a 40 estacions, es guarden 24 hores, s'usen per a la descodificació a priori en les activitats amb intercanvi de locator.",
    "Até 40 chamadores, guardados 24 horas, usados na descodificação a priori nas atividades com troca de locator.",
    "Până la 40 de stații, păstrate 24 de ore, folosite pentru decodarea a priori în activitățile cu schimb de locator.",
    "Op til 40 kaldende, gemmes i 24 timer, bruges til a priori-afkodning i aktiviteterne med udveksling af locator.",
    "Do 40 wołających, przechowywani 24 godziny, używani do dekodowania a priori w aktywnościach z wymianą lokatorów.",
    "Jusqu'à 40 appelants, gardés 24 heures, utilisés pour le décodage a priori dans les activités avec échange de locator.",
    "Até 40 chamadores, mantidos 24 horas, usados na decodificação a priori nas atividades com troca de locator.",
    "Opptil 40 anropere, lagres i 24 timer, brukes til a priori-dekoding i aktivitetene med utveksling av lokator.",
    "Fino a 40 chiamanti, tenuti 24 ore, usati per la decodifica a priori nelle attività con scambio di locatore.",
    "Až 40 volajících, uchovávají se 24 hodin, používají se pro dekódování a priori v aktivitách s výměnou lokátorů.")),
(PW, "The list is used in Q65 mode.", T(
    "Списъкът се използва в режим Q65.", "Список используется в режиме Q65.", "该列表用于 Q65 模式。", "該列表用於 Q65 模式。",
    "La lista se usa en el modo Q65.", "La llista s'usa en el mode Q65.", "A lista é usada no modo Q65.", "Lista este folosită în modul Q65.",
    "Listen bruges i Q65-tilstand.", "Lista jest używana w trybie Q65.", "La liste sert en mode Q65.", "A lista é usada no modo Q65.",
    "Listen brukes i Q65-modus.", "L'elenco è usato nel modo Q65.", "Seznam se používá v režimu Q65.")),
(PW, "Q65 Pileup is off: Q65 menu, or right-click on a Q65 mode button.", T(
    "Q65 Pileup е изключен: меню Q65 или десен бутон върху бутон на режим Q65.", "Q65 Pileup выключен: меню Q65 или правый щелчок по кнопке режима Q65.",
    "Q65 Pileup 已关闭：Q65 菜单，或右键单击 Q65 模式按钮。", "Q65 Pileup 已關閉：Q65 選單，或右鍵單擊 Q65 模式按鈕。",
    "Q65 Pileup está desactivado: menú Q65, o clic derecho en un botón de modo Q65.", "Q65 Pileup està desactivat: menú Q65, o clic dret en un botó de mode Q65.",
    "Q65 Pileup está desligado: menu Q65, ou clique direito num botão de modo Q65.", "Q65 Pileup este oprit: meniul Q65 sau clic dreapta pe un buton de mod Q65.",
    "Q65 Pileup er slået fra: menuen Q65, eller højreklik på en Q65-tilstandsknap.", "Q65 Pileup jest wyłączony: menu Q65 lub prawy klik na przycisku trybu Q65.",
    "Q65 Pileup est désactivé : menu Q65, ou clic droit sur un bouton de mode Q65.", "Q65 Pileup está desligado: menu Q65, ou clique direito em um botão de modo Q65.",
    "Q65 Pileup er slått av: Q65-menyen, eller høyreklikk på en Q65-modusknapp.", "Q65 Pileup è spento: menu Q65, o clic destro su un pulsante di modo Q65.",
    "Q65 Pileup je vypnutý: nabídka Q65 nebo pravé tlačítko na tlačítku režimu Q65.")),
(PW, "Callers: %1", T("Викащи: %1", "Вызывающих: %1", "呼叫者：%1", "呼叫者：%1", "Llamantes: %1", "Estacions: %1", "Chamadores: %1", "Stații: %1",
    "Kaldende: %1", "Wołający: %1", "Appelants : %1", "Chamadores: %1", "Anropere: %1", "Chiamanti: %1", "Volající: %1")),
(PW, "Erase the list of Q65 callers?", T(
    "Да се изтрие ли списъкът с викащите станции Q65?", "Очистить список вызывающих станций Q65?", "清除 Q65 呼叫者列表？", "清除 Q65 呼叫者列表？",
    "¿Borrar la lista de llamantes Q65?", "Voleu esborrar la llista d'estacions Q65 que criden?", "Apagar a lista de chamadores Q65?",
    "Ștergeți lista stațiilor Q65 care cheamă?", "Slet listen over Q65-kaldende?", "Wyczyścić listę wołających Q65?", "Effacer la liste des appelants Q65 ?",
    "Apagar a lista de chamadores Q65?", "Slette listen over Q65-anropere?", "Cancellare l'elenco dei chiamanti Q65?", "Smazat seznam volajících Q65?")),
("Main_Ms", "Q65 Pileup", T("Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup",
    "Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup", "Q65 Pileup")),
("Main_Ms", "right-click on a Q65 button", T(
    "десен бутон върху бутон Q65", "правый щелчок по кнопке Q65", "右键单击 Q65 按钮", "右鍵單擊 Q65 按鈕", "clic derecho en un botón Q65",
    "clic dret en un botó Q65", "clique direito num botão Q65", "clic dreapta pe un buton Q65", "højreklik på en Q65-knap", "prawy klik na przycisku Q65",
    "clic droit sur un bouton Q65", "clique direito em um botão Q65", "høyreklikk på en Q65-knapp", "clic destro su un pulsante Q65",
    "pravé tlačítko na tlačítku Q65")),
("Main_Ms", "Q65 Pileup - Callers", T(
    "Q65 Pileup - викащи станции", "Q65 Pileup - вызывающие станции", "Q65 Pileup - 呼叫者", "Q65 Pileup - 呼叫者",
    "Q65 Pileup - Llamantes", "Q65 Pileup - Estacions que criden", "Q65 Pileup - Chamadores", "Q65 Pileup - Stații care cheamă",
    "Q65 Pileup - Kaldende", "Q65 Pileup - Wołający", "Q65 Pileup - Appelants", "Q65 Pileup - Chamadores",
    "Q65 Pileup - Anropere", "Q65 Pileup - Chiamanti", "Q65 Pileup - Volající")),
# IC8TEM v38: suspicious JT65 Deep Search decodes (neural network)
("Main_Ms", "Mark Suspicious Decodes (Neural Network)", T(
    "Отбелязване на съмнителни декодирания (невронна мрежа)", "Отмечать сомнительные декодирования (нейронная сеть)",
    "标记可疑解码（神经网络）", "標記可疑解碼（神經網絡）", "Marcar decodificaciones sospechosas (red neuronal)",
    "Marca les descodificacions sospitoses (xarxa neuronal)", "Marcar descodificações suspeitas (rede neuronal)",
    "Marchează decodările suspecte (rețea neuronală)", "Markér mistænkelige afkodninger (neuralt netværk)",
    "Oznaczaj podejrzane dekodowania (sieć neuronowa)", "Marquer les décodages suspects (réseau neuronal)",
    "Marcar decodificações suspeitas (rede neural)", "Merk mistenkelige dekodinger (nevralt nettverk)",
    "Segna le decodifiche sospette (rete neurale)", "Označit podezřelá dekódování (neuronová síť)")),
("DecodeList", "Suspicious decode (neural network): it may be false", T(
    "Съмнително декодиране (невронна мрежа): може да е грешно", "Сомнительное декодирование (нейронная сеть): может быть ложным",
    "可疑解码（神经网络）：可能是错误的", "可疑解碼（神經網絡）：可能是錯誤的", "Decodificación sospechosa (red neuronal): puede ser falsa",
    "Descodificació sospitosa (xarxa neuronal): pot ser falsa", "Descodificação suspeita (rede neuronal): pode ser falsa",
    "Decodare suspectă (rețea neuronală): poate fi falsă", "Mistænkelig afkodning (neuralt netværk): den kan være falsk",
    "Podejrzane dekodowanie (sieć neuronowa): może być fałszywe", "Décodage suspect (réseau neuronal) : il peut être faux",
    "Decodificação suspeita (rede neural): pode ser falsa", "Mistenkelig dekoding (nevralt nettverk): den kan være falsk",
    "Decodifica sospetta (rete neurale): potrebbe essere falsa", "Podezřelé dekódování (neuronová síť): může být falešné")),
("DecodeList", "Suspicious decode (low Deep Search quality): it may be false", T(
    "Съмнително декодиране (ниско качество на Deep Search): може да е грешно", "Сомнительное декодирование (низкое качество Deep Search): может быть ложным",
    "可疑解码（Deep Search 质量低）：可能是错误的", "可疑解碼（Deep Search 質量低）：可能是錯誤的", "Decodificación sospechosa (calidad Deep Search baja): puede ser falsa",
    "Descodificació sospitosa (qualitat Deep Search baixa): pot ser falsa", "Descodificação suspeita (qualidade Deep Search baixa): pode ser falsa",
    "Decodare suspectă (calitate Deep Search scăzută): poate fi falsă", "Mistænkelig afkodning (lav Deep Search-kvalitet): den kan være falsk",
    "Podejrzane dekodowanie (niska jakość Deep Search): może być fałszywe", "Décodage suspect (qualité Deep Search faible) : il peut être faux",
    "Decodificação suspeita (qualidade Deep Search baixa): pode ser falsa", "Mistenkelig dekoding (lav Deep Search-kvalitet): den kan være falsk",
    "Decodifica sospetta (qualità Deep Search bassa): potrebbe essere falsa", "Podezřelé dekódování (nízká kvalita Deep Search): může být falešné")),
# IC8TEM base from VU2CPL's ideas (2026-12-02): V4 network status, V11 automatic log, V12/V5 TCI
("RadioAndNetW", "UDP error", T(
    "Грешка UDP", "Ошибка UDP", "UDP 错误", "UDP 錯誤", "Error UDP", "Error UDP", "Erro UDP", "Eroare UDP",
    "UDP-fejl", "Błąd UDP", "Erreur UDP", "Erro UDP", "UDP-feil", "Errore UDP", "Chyba UDP")),
("RadioAndNetW", "Reconnect", T(
    "Свържи отново", "Переподключить", "重新连接", "重新連接", "Reconectar", "Reconnecta", "Religar", "Reconectare",
    "Genopret forbindelse", "Połącz ponownie", "Reconnecter", "Reconectar", "Koble til igjen", "Riconnetti", "Znovu připojit")),
("RadioAndNetW", "Status", T(
    "Състояние", "Состояние", "状态", "狀態", "Estado", "Estat", "Estado", "Stare",
    "Status", "Stan", "État", "Status", "Status", "Stato", "Stav")),
("RadioAndNetW", "idle", T(
    "в покой", "ожидание", "空闲", "閒置", "inactivo", "inactiu", "inativo", "inactiv",
    "inaktiv", "bezczynny", "inactif", "ocioso", "inaktiv", "inattivo", "nečinný")),
("RadioAndNetW", "connected", T(
    "свързан", "подключено", "已连接", "已連接", "conectado", "connectat", "ligado", "conectat",
    "forbundet", "połączono", "connecté", "conectado", "tilkoblet", "connesso", "připojeno")),
("RadioAndNetW", "not connected", T(
    "не е свързан", "не подключено", "未连接", "未連接", "no conectado", "no connectat", "não ligado", "neconectat",
    "ikke forbundet", "brak połączenia", "non connecté", "não conectado", "ikke tilkoblet", "non connesso", "nepřipojeno")),
("RadioAndNetW", "sent", T(
    "изпратено", "отправлено", "已发送", "已發送", "enviado", "enviat", "enviado", "trimis",
    "sendt", "wysłano", "envoyé", "enviado", "sendt", "inviato", "odesláno")),
("RadioAndNetW", "not connected — last QSO not sent", T(
    "не е свързан — последното QSO не е изпратено", "не подключено — последнее QSO не отправлено",
    "未连接 — 最后一个 QSO 未发送", "未連接 — 最後一個 QSO 未發送", "no conectado — último QSO no enviado",
    "no connectat — darrer QSO no enviat", "não ligado — último QSO não enviado", "neconectat — ultimul QSO nu a fost trimis",
    "ikke forbundet — sidste QSO ikke sendt", "brak połączenia — ostatnie QSO nie zostało wysłane",
    "non connecté — dernier QSO non envoyé", "não conectado — último QSO não enviado", "ikke tilkoblet — siste QSO ikke sendt",
    "non connesso — ultimo QSO non inviato", "nepřipojeno — poslední QSO neodesláno")),
("HvTxW", "ALREADY IN LOG", T(
    "ВЕЧЕ В ЛОГА", "УЖЕ В ЖУРНАЛЕ", "已在日志中", "已在日誌中", "YA EN EL LOG", "JA AL LOG", "JÁ NO LOG", "DEJA ÎN LOG",
    "ALLEREDE I LOGGEN", "JUŻ W LOGU", "DÉJÀ DANS LE LOG", "JÁ NO LOG", "ALLEREDE I LOGGEN", "GIÀ NEL LOG", "UŽ V DENÍKU")),
("HvTxW", "Automatic log not repeated: the same call, band and mode is already in the log from the last 10 minutes", T(
    "Автоматичното записване не се повтаря: същият позивен, обхват и вид работа вече са в лога от последните 10 минути",
    "Автоматическая запись не повторена: тот же позывной, диапазон и вид связи уже есть в журнале за последние 10 минут",
    "未重复自动记录：相同的呼号、波段和模式在最近 10 分钟内已记录在日志中",
    "未重複自動記錄：相同的呼號、波段和模式在最近 10 分鐘內已記錄在日誌中",
    "Registro automático no repetido: el mismo indicativo, banda y modo ya está en el log de los últimos 10 minutos",
    "Registre automàtic no repetit: el mateix indicatiu, banda i mode ja és al log dels darrers 10 minuts",
    "Registo automático não repetido: o mesmo indicativo, banda e modo já está no log dos últimos 10 minutos",
    "Înregistrarea automată nu se repetă: același indicativ, bandă și mod sunt deja în log din ultimele 10 minute",
    "Automatisk logning ikke gentaget: samme kaldesignal, bånd og mode er allerede i loggen fra de sidste 10 minutter",
    "Automatyczny wpis nie został powtórzony: ten sam znak, pasmo i emisja są już w logu z ostatnich 10 minut",
    "Enregistrement automatique non répété : le même indicatif, la même bande et le même mode sont déjà dans le log des 10 dernières minutes",
    "Registro automático não repetido: o mesmo indicativo, banda e modo já está no log dos últimos 10 minutos",
    "Automatisk logging ikke gjentatt: samme kallesignal, bånd og modus er allerede i loggen fra de siste 10 minuttene",
    "Registrazione automatica non ripetuta: stesso nominativo, banda e modo già nel log degli ultimi 10 minuti",
    "Automatický zápis se neopakuje: stejná značka, pásmo a druh provozu už jsou v deníku z posledních 10 minut")),
("Network", "Connection lost", T(
    "Връзката е прекъсната", "Связь потеряна", "连接已断开", "連接已中斷", "Conexión perdida", "Connexió perduda",
    "Ligação perdida", "Conexiune pierdută", "Forbindelsen er tabt", "Utracono połączenie", "Connexion perdue",
    "Conexão perdida", "Forbindelsen er brutt", "Collegamento perso", "Spojení ztraceno")),
("Network", "reconnecting every 5 s", T(
    "ново свързване на всеки 5 s", "переподключение каждые 5 с", "每 5 秒重新连接", "每 5 秒重新連接",
    "reconectando cada 5 s", "reconnectant cada 5 s", "a religar a cada 5 s", "reconectare la fiecare 5 s",
    "genopretter forbindelse hvert 5. s", "ponowne łączenie co 5 s", "reconnexion toutes les 5 s",
    "reconectando a cada 5 s", "kobler til igjen hvert 5. s", "nuovo tentativo ogni 5 s", "nové připojení každých 5 s")),
("Network", "TCI audio is back", T(
    "TCI аудиото се върна", "Звук TCI восстановлен", "TCI 音频已恢复", "TCI 音訊已恢復", "El audio TCI ha vuelto",
    "L'àudio TCI ha tornat", "O áudio TCI voltou", "Audio TCI a revenit", "TCI-lyden er tilbage", "Dźwięk TCI powrócił",
    "L'audio TCI est revenu", "O áudio TCI voltou", "TCI-lyden er tilbake", "Audio TCI tornato", "Zvuk TCI je zpět")),
("Network", "No audio from the SDR program for 20 s: check its audio settings, or disconnect and connect again", T(
    "Няма аудио от SDR програмата от 20 s: проверете аудио настройките ѝ или прекъснете и свържете отново",
    "Нет звука от программы SDR уже 20 с: проверьте её настройки звука или отключитесь и подключитесь снова",
    "20 秒内没有来自 SDR 程序的音频：请检查其音频设置，或断开后重新连接",
    "20 秒內沒有來自 SDR 程式的音訊：請檢查其音訊設定，或中斷後重新連接",
    "Sin audio del programa SDR durante 20 s: revise sus ajustes de audio, o desconecte y vuelva a conectar",
    "Sense àudio del programa SDR durant 20 s: reviseu-ne els ajustos d'àudio, o desconnecteu i torneu a connectar",
    "Sem áudio do programa SDR há 20 s: verifique as definições de áudio, ou desligue e volte a ligar",
    "Fără audio de la programul SDR de 20 s: verificați setările audio sau deconectați și conectați din nou",
    "Ingen lyd fra SDR-programmet i 20 s: kontroller dets lydindstillinger, eller afbryd og forbind igen",
    "Brak dźwięku z programu SDR od 20 s: sprawdź jego ustawienia audio albo rozłącz i połącz ponownie",
    "Aucun audio du programme SDR depuis 20 s : vérifiez ses réglages audio, ou déconnectez et reconnectez",
    "Sem áudio do programa SDR há 20 s: verifique as configurações de áudio, ou desconecte e conecte de novo",
    "Ingen lyd fra SDR-programmet på 20 s: sjekk lydinnstillingene, eller koble fra og til igjen",
    "Nessun audio dal programma SDR da 20 s: controllate le sue impostazioni audio, oppure disconnettete e riconnettete",
    "Žádný zvuk z programu SDR po 20 s: zkontrolujte jeho nastavení zvuku, nebo se odpojte a znovu připojte")),
# IC8TEM V8 Club Log DXCC status and alerts (idea of VU2CPL, JTDX-VU)
("HvClubLogDxcc", "A DXCC never worked in this group of modes (CW, Phone or Data) on any band", T(
    "DXCC, с който никога не е работено в тази група видове работа (CW, фония или данни) на никой обхват", "DXCC, с которым никогда не было связи в этой группе видов связи (CW, телефон или цифра) ни на одном диапазоне", "在任何波段上从未以该模式组（CW、话音或数据）通联过的 DXCC", "在任何波段上從未以該模式組（CW、話音或數據）通聯過的 DXCC", "Un DXCC nunca trabajado en este grupo de modos (CW, fonía o datos) en ninguna banda", "Un DXCC mai treballat en aquest grup de modes (CW, fonia o dades) en cap banda", "Um DXCC nunca trabalhado neste grupo de modos (CW, fonia ou dados) em nenhuma banda", "Un DXCC nelucrat niciodată în acest grup de moduri (CW, fonie sau date) pe nicio bandă", "Et DXCC, der aldrig er kørt i denne gruppe af modes (CW, fone eller data) på noget bånd", "DXCC, z którym nigdy nie pracowano w tej grupie emisji (CW, fonia lub dane) na żadnym paśmie", "Un DXCC jamais contacté dans ce groupe de modes (CW, phonie ou données) sur aucune bande", "Um DXCC nunca trabalhado neste grupo de modos (CW, fonia ou dados) em nenhuma banda", "Et DXCC som aldri er kjørt i denne gruppen av moduser (CW, fone eller data) på noe bånd", "Un DXCC mai collegato in questo gruppo di modi (CW, fonia o dati) su nessuna banda", "DXCC, se kterým nikdy nebylo spojení v této skupině druhů provozu (CW, fonie nebo data) na žádném pásmu")),
("HvClubLogDxcc", "ATNO (new DXCC)", T(
    "ATNO (нов DXCC)", "ATNO (новый DXCC)", "ATNO（新 DXCC）", "ATNO（新 DXCC）", "ATNO (DXCC nuevo)", "ATNO (DXCC nou)", "ATNO (DXCC novo)", "ATNO (DXCC nou)", "ATNO (nyt DXCC)", "ATNO (nowy DXCC)", "ATNO (nouveau DXCC)", "ATNO (DXCC novo)", "ATNO (nytt DXCC)", "ATNO (nuovo DXCC)", "ATNO (nové DXCC)")),
("HvClubLogDxcc", "Alerts for needed DXCC (Club Log and MSHV log)", T(
    "Сигнали за нужни DXCC (Club Log и лога на MSHV)", "Оповещения о нужных DXCC (Club Log и журнал MSHV)", "所需 DXCC 提醒（Club Log 和 MSHV 日志）", "所需 DXCC 提醒（Club Log 及 MSHV 日誌）", "Avisos de DXCC necesarios (Club Log y log de MSHV)", "Avisos de DXCC necessaris (Club Log i log de MSHV)", "Alertas de DXCC necessários (Club Log e log do MSHV)", "Alerte pentru DXCC necesare (Club Log și logul MSHV)", "Alarmer for manglende DXCC (Club Log og MSHV-loggen)", "Alerty o potrzebnych DXCC (Club Log i log MSHV)", "Alertes pour les DXCC manquants (Club Log et log de MSHV)", "Alertas de DXCC necessários (Club Log e log do MSHV)", "Varsler for manglende DXCC (Club Log og MSHV-loggen)", "Avvisi per i DXCC mancanti (Club Log e log di MSHV)", "Upozornění na chybějící DXCC (Club Log a deník MSHV)")),
("HvClubLogDxcc", "Bot token:", T(
    "Токен на бота:", "Токен бота:", "机器人令牌：", "機械人權杖：", "Token del bot:", "Testimoni del bot:", "Token do bot:", "Token bot:", "Bot-token:", "Token bota:", "Jeton du bot :", "Token do bot:", "Bot-token:", "Token del bot:", "Token bota:")),
("HvClubLogDxcc", "Chat ID:", T(
    "ID на чата:", "ID чата:", "聊天 ID：", "聊天 ID：", "ID del chat:", "ID del xat:", "ID do chat:", "ID chat:", "Chat-ID:", "ID czatu:", "ID du chat :", "ID do chat:", "Chat-ID:", "ID della chat:", "ID chatu:")),
("HvClubLogDxcc", "Club Log DXCC Status And Alerts", T(
    "Club Log: DXCC статус и сигнали", "Club Log: статус DXCC и оповещения", "Club Log DXCC 状态和提醒", "Club Log DXCC 狀態及提醒", "Club Log: estado DXCC y avisos", "Club Log: estat DXCC i avisos", "Club Log: estado DXCC e alertas", "Club Log: stare DXCC și alerte", "Club Log: DXCC-status og alarmer", "Club Log: stan DXCC i alerty", "Club Log : état DXCC et alertes", "Club Log: status DXCC e alertas", "Club Log: DXCC-status og varsler", "Club Log: stato DXCC e avvisi", "Club Log: stav DXCC a upozornění")),
("HvClubLogDxcc", "Club Log DXCC status", T(
    "DXCC статус от Club Log", "Статус DXCC из Club Log", "Club Log DXCC 状态", "Club Log DXCC 狀態", "Estado DXCC de Club Log", "Estat DXCC de Club Log", "Estado DXCC do Club Log", "Stare DXCC din Club Log", "DXCC-status fra Club Log", "Stan DXCC z Club Log", "État DXCC de Club Log", "Status DXCC do Club Log", "DXCC-status fra Club Log", "Stato DXCC da Club Log", "Stav DXCC z Club Log")),
("HvClubLogDxcc", "Club Log download failed: %1", T(
    "Изтеглянето от Club Log не успя: %1", "Ошибка загрузки из Club Log: %1", "Club Log 下载失败：%1", "Club Log 下載失敗：%1", "Falló la descarga de Club Log: %1", "Ha fallat la baixada de Club Log: %1", "Falhou a transferência do Club Log: %1", "Descărcarea din Club Log a eșuat: %1", "Hentning fra Club Log mislykkedes: %1", "Pobieranie z Club Log nie powiodło się: %1", "Échec du téléchargement depuis Club Log : %1", "Falha no download do Club Log: %1", "Nedlasting fra Club Log mislyktes: %1", "Scaricamento da Club Log non riuscito: %1", "Stažení z Club Log se nezdařilo: %1")),
("HvClubLogDxcc", "Club Log: %1 QSOs, downloaded %2 UTC", T(
    "Club Log: %1 QSO, изтеглени %2 UTC", "Club Log: %1 QSO, загружено %2 UTC", "Club Log：%1 个 QSO，下载于 %2 UTC", "Club Log：%1 個 QSO，下載於 %2 UTC", "Club Log: %1 QSO, descargados %2 UTC", "Club Log: %1 QSO, baixats %2 UTC", "Club Log: %1 QSO, transferidos %2 UTC", "Club Log: %1 QSO, descărcate %2 UTC", "Club Log: %1 QSO'er, hentet %2 UTC", "Club Log: %1 QSO, pobrano %2 UTC", "Club Log : %1 QSO, téléchargés le %2 UTC", "Club Log: %1 QSOs, baixados %2 UTC", "Club Log: %1 QSO-er, lastet ned %2 UTC", "Club Log: %1 QSO, scaricati il %2 UTC", "Club Log: %1 QSO, staženo %2 UTC")),
("HvClubLogDxcc", "Club Log: downloading the log of %1 ...", T(
    "Club Log: изтегляне на лога на %1 ...", "Club Log: загрузка журнала %1 ...", "Club Log：正在下载 %1 的日志 ...", "Club Log：正在下載 %1 的日誌 ...", "Club Log: descargando el log de %1 ...", "Club Log: baixant el log de %1 ...", "Club Log: a transferir o log de %1 ...", "Club Log: se descarcă logul lui %1 ...", "Club Log: henter loggen for %1 ...", "Club Log: pobieranie logu %1 ...", "Club Log : téléchargement du log de %1 ...", "Club Log: baixando o log de %1 ...", "Club Log: laster ned loggen til %1 ...", "Club Log: scaricamento del log di %1 ...", "Club Log: stahuje se deník %1 ...")),
("HvClubLogDxcc", "Club Log: email, password and call are needed (Club Log upload settings)", T(
    "Club Log: нужни са имейл, парола и позивна (настройки за качване в Club Log)", "Club Log: нужны email, пароль и позывной (настройки выгрузки в Club Log)", "Club Log：需要电子邮件、密码和呼号（Club Log 上传设置）", "Club Log：需要電子郵件、密碼及呼號（Club Log 上傳設定）", "Club Log: se necesitan correo, contraseña e indicativo (ajustes de subida a Club Log)", "Club Log: calen correu, contrasenya i indicatiu (ajustos de pujada a Club Log)", "Club Log: são necessários email, palavra-passe e indicativo (definições de envio para o Club Log)", "Club Log: sunt necesare email, parolă și indicativ (setările de încărcare Club Log)", "Club Log: e-mail, adgangskode og kaldesignal er nødvendige (indstillinger for upload til Club Log)", "Club Log: potrzebne są e-mail, hasło i znak (ustawienia wysyłania do Club Log)", "Club Log : e-mail, mot de passe et indicatif sont nécessaires (réglages d'envoi vers Club Log)", "Club Log: são necessários e-mail, senha e indicativo (configurações de envio ao Club Log)", "Club Log: e-post, passord og kallesignal trengs (innstillinger for opplasting til Club Log)", "Club Log: servono email, password e nominativo (impostazioni del caricamento su Club Log)", "Club Log: je potřeba e-mail, heslo a značka (nastavení nahrávání do Club Log)")),
("HvClubLogDxcc", "Club Log: not downloaded yet", T(
    "Club Log: още не е изтеглен", "Club Log: ещё не загружено", "Club Log：尚未下载", "Club Log：尚未下載", "Club Log: aún no descargado", "Club Log: encara no baixat", "Club Log: ainda não transferido", "Club Log: încă nedescărcat", "Club Log: endnu ikke hentet", "Club Log: jeszcze nie pobrano", "Club Log : pas encore téléchargé", "Club Log: ainda não baixado", "Club Log: ikke lastet ned ennå", "Club Log: non ancora scaricato", "Club Log: zatím nestaženo")),
("HvClubLogDxcc", "Desktop notification", T(
    "Известие на работния плот", "Уведомление на рабочем столе", "桌面通知", "桌面通知", "Notificación de escritorio", "Notificació d'escriptori", "Notificação no ambiente de trabalho", "Notificare pe desktop", "Skrivebordsmeddelelse", "Powiadomienie na pulpicie", "Notification sur le bureau", "Notificação na área de trabalho", "Skrivebordsvarsel", "Notifica sul desktop", "Oznámení na ploše")),
("HvClubLogDxcc", "Download Now", T(
    "Изтегли сега", "Загрузить сейчас", "立即下载", "立即下載", "Descargar ahora", "Baixa ara", "Transferir agora", "Descarcă acum", "Hent nu", "Pobierz teraz", "Télécharger maintenant", "Baixar agora", "Last ned nå", "Scarica ora", "Stáhnout nyní")),
("HvClubLogDxcc", "Download my Club Log log every day (DXCC status for the alerts)", T(
    "Изтегляй моя лог от Club Log всеки ден (DXCC статус за сигналите)", "Загружать мой журнал из Club Log каждый день (статус DXCC для оповещений)", "每天下载我的 Club Log 日志（用于提醒的 DXCC 状态）", "每天下載我的 Club Log 日誌（用於提醒的 DXCC 狀態）", "Descargar mi log de Club Log cada día (estado DXCC para los avisos)", "Baixa el meu log de Club Log cada dia (estat DXCC per als avisos)", "Transferir o meu log do Club Log todos os dias (estado DXCC para os alertas)", "Descarcă zilnic logul meu din Club Log (stare DXCC pentru alerte)", "Hent min Club Log-log hver dag (DXCC-status til alarmerne)", "Pobieraj codziennie mój log z Club Log (stan DXCC dla alertów)", "Télécharger mon log Club Log chaque jour (état DXCC pour les alertes)", "Baixar meu log do Club Log todo dia (status DXCC para os alertas)", "Last ned Club Log-loggen min hver dag (DXCC-status for varslene)", "Scarica ogni giorno il mio log da Club Log (stato DXCC per gli avvisi)", "Každý den stáhnout můj deník z Club Log (stav DXCC pro upozornění)")),
("HvClubLogDxcc", "HTTPS is not available (no OpenSSL and no curl)", T(
    "HTTPS не е налично (няма OpenSSL и curl)", "HTTPS недоступен (нет OpenSSL и curl)", "HTTPS 不可用（没有 OpenSSL 和 curl）", "HTTPS 不可用（沒有 OpenSSL 及 curl）", "HTTPS no disponible (sin OpenSSL ni curl)", "HTTPS no disponible (sense OpenSSL ni curl)", "HTTPS indisponível (sem OpenSSL nem curl)", "HTTPS indisponibil (fără OpenSSL și curl)", "HTTPS er ikke tilgængelig (ingen OpenSSL og ingen curl)", "HTTPS niedostępne (brak OpenSSL i curl)", "HTTPS indisponible (ni OpenSSL ni curl)", "HTTPS indisponível (sem OpenSSL nem curl)", "HTTPS er ikke tilgjengelig (ingen OpenSSL og ingen curl)", "HTTPS non disponibile (né OpenSSL né curl)", "HTTPS není k dispozici (chybí OpenSSL i curl)")),
("HvClubLogDxcc", "It uses the email, the password (better an Application Password of Club Log) and the call of the Club Log upload.", T(
    "Използва имейла, паролата (по-добре парола за приложение от Club Log) и позивната от качването в Club Log.", "Используются email, пароль (лучше пароль приложения Club Log) и позывной из настроек выгрузки в Club Log.", "使用 Club Log 上传设置中的电子邮件、密码（最好是 Club Log 的应用程序密码）和呼号。", "使用 Club Log 上傳設定中的電子郵件、密碼（最好是 Club Log 的應用程式密碼）及呼號。", "Usa el correo, la contraseña (mejor una contraseña de aplicación de Club Log) y el indicativo de la subida a Club Log.", "Fa servir el correu, la contrasenya (millor una contrasenya d'aplicació de Club Log) i l'indicatiu de la pujada a Club Log.", "Usa o email, a palavra-passe (de preferência uma palavra-passe de aplicação do Club Log) e o indicativo do envio para o Club Log.", "Folosește emailul, parola (mai bine o parolă de aplicație Club Log) și indicativul de la încărcarea în Club Log.", "Bruger e-mail, adgangskode (helst en Club Log-applikationsadgangskode) og kaldesignal fra upload til Club Log.", "Używa e-maila, hasła (lepiej hasła aplikacji Club Log) i znaku z wysyłania do Club Log.", "Utilise l'e-mail, le mot de passe (de préférence un mot de passe d'application Club Log) et l'indicatif de l'envoi vers Club Log.", "Usa o e-mail, a senha (de preferência uma senha de aplicativo do Club Log) e o indicativo do envio ao Club Log.", "Bruker e-post, passord (helst et Club Log-applikasjonspassord) og kallesignal fra opplastingen til Club Log.", "Usa l'email, la password (meglio una password per applicazioni di Club Log) e il nominativo del caricamento su Club Log.", "Používá e-mail, heslo (raději heslo aplikace Club Log) a značku z nahrávání do Club Log.")),
("HvClubLogDxcc", "New band", T(
    "Нов обхват", "Новый диапазон", "新波段", "新波段", "Banda nueva", "Banda nova", "Banda nova", "Bandă nouă", "Nyt bånd", "Nowe pasmo", "Nouvelle bande", "Banda nova", "Nytt bånd", "Nuova banda", "Nové pásmo")),
("HvClubLogDxcc", "New mode (CW, Phone, Data)", T(
    "Нов вид работа (CW, фония, данни)", "Новый вид связи (CW, телефон, цифра)", "新模式（CW、话音、数据）", "新模式（CW、話音、數據）", "Modo nuevo (CW, fonía, datos)", "Mode nou (CW, fonia, dades)", "Modo novo (CW, fonia, dados)", "Mod nou (CW, fonie, date)", "Ny mode (CW, fone, data)", "Nowa emisja (CW, fonia, dane)", "Nouveau mode (CW, phonie, données)", "Modo novo (CW, fonia, dados)", "Ny modus (CW, fone, data)", "Nuovo modo (CW, fonia, dati)", "Nový druh provozu (CW, fonie, data)")),
("HvClubLogDxcc", "New mode", T(
    "Нов вид работа", "Новый вид связи", "新模式", "新模式", "Modo nuevo", "Mode nou", "Modo novo", "Mod nou", "Ny mode", "Nowa emisja", "Nouveau mode", "Modo novo", "Ny modus", "Nuovo modo", "Nový druh provozu")),
("HvClubLogDxcc", "Repeat for the same call, band and mode after:", T(
    "Повтори за същата позивна, обхват и вид работа след:", "Повторять для того же позывного, диапазона и вида связи через:", "同一呼号、波段和模式的重复间隔：", "同一呼號、波段及模式的重複間隔：", "Repetir para el mismo indicativo, banda y modo tras:", "Repeteix per al mateix indicatiu, banda i mode després de:", "Repetir para o mesmo indicativo, banda e modo após:", "Repetă pentru același indicativ, bandă și mod după:", "Gentag for samme kaldesignal, bånd og mode efter:", "Powtórz dla tego samego znaku, pasma i emisji po:", "Répéter pour le même indicatif, la même bande et le même mode après :", "Repetir para o mesmo indicativo, banda e modo após:", "Gjenta for samme kallesignal, bånd og modus etter:", "Ripeti per lo stesso nominativo, banda e modo dopo:", "Opakovat pro stejnou značku, pásmo a druh provozu po:")),
("HvClubLogDxcc", "Send test", T(
    "Изпрати проба", "Отправить тест", "发送测试", "發送測試", "Enviar prueba", "Envia una prova", "Enviar teste", "Trimite test", "Send test", "Wyślij test", "Envoyer un test", "Enviar teste", "Send test", "Invia prova", "Odeslat test")),
("HvClubLogDxcc", "Telegram bot token and chat ID are needed.", T(
    "Нужни са токенът на бота в Telegram и ID на чата.", "Нужны токен бота Telegram и ID чата.", "需要 Telegram 机器人令牌和聊天 ID。", "需要 Telegram 機械人權杖及聊天 ID。", "Se necesitan el token del bot de Telegram y el ID del chat.", "Calen el testimoni del bot de Telegram i l'ID del xat.", "São necessários o token do bot do Telegram e o ID do chat.", "Sunt necesare tokenul botului Telegram și ID-ul chatului.", "Telegram-bot-token og chat-ID er nødvendige.", "Potrzebne są token bota Telegram i ID czatu.", "Le jeton du bot Telegram et l'ID du chat sont nécessaires.", "São necessários o token do bot do Telegram e o ID do chat.", "Telegram-bot-token og chat-ID trengs.", "Servono il token del bot di Telegram e l'ID della chat.", "Je potřeba token bota Telegram a ID chatu.")),
("HvClubLogDxcc", "Telegram send failed: %1", T(
    "Изпращането към Telegram не успя: %1", "Ошибка отправки в Telegram: %1", "Telegram 发送失败：%1", "Telegram 發送失敗：%1", "Falló el envío a Telegram: %1", "Ha fallat l'enviament a Telegram: %1", "Falhou o envio para o Telegram: %1", "Trimiterea pe Telegram a eșuat: %1", "Afsendelse til Telegram mislykkedes: %1", "Wysyłanie do Telegram nie powiodło się: %1", "Échec de l'envoi vers Telegram : %1", "Falha no envio ao Telegram: %1", "Sending til Telegram mislyktes: %1", "Invio a Telegram non riuscito: %1", "Odeslání do Telegramu se nezdařilo: %1")),
("HvClubLogDxcc", "Telegram test message sent.", T(
    "Пробното съобщение в Telegram е изпратено.", "Тестовое сообщение в Telegram отправлено.", "Telegram 测试消息已发送。", "Telegram 測試訊息已發送。", "Mensaje de prueba de Telegram enviado.", "Missatge de prova de Telegram enviat.", "Mensagem de teste do Telegram enviada.", "Mesajul de test Telegram a fost trimis.", "Testbesked til Telegram er sendt.", "Wysłano wiadomość testową Telegram.", "Message de test Telegram envoyé.", "Mensagem de teste do Telegram enviada.", "Testmelding til Telegram er sendt.", "Messaggio di prova su Telegram inviato.", "Testovací zpráva do Telegramu odeslána.")),
("HvClubLogDxcc", "Test alert from MSHV-IC8TEM", T(
    "Пробен сигнал от MSHV-IC8TEM", "Тестовое оповещение от MSHV-IC8TEM", "来自 MSHV-IC8TEM 的测试提醒", "來自 MSHV-IC8TEM 的測試提醒", "Aviso de prueba de MSHV-IC8TEM", "Avís de prova de MSHV-IC8TEM", "Alerta de teste do MSHV-IC8TEM", "Alertă de test de la MSHV-IC8TEM", "Testalarm fra MSHV-IC8TEM", "Alert testowy z MSHV-IC8TEM", "Alerte de test de MSHV-IC8TEM", "Alerta de teste do MSHV-IC8TEM", "Testvarsel fra MSHV-IC8TEM", "Avviso di prova da MSHV-IC8TEM", "Testovací upozornění z MSHV-IC8TEM")),
("HvClubLogDxcc", "The token is kept in the settings folder of MSHV-IC8TEM", T(
    "Токенът се пази в папката с настройки на MSHV-IC8TEM", "Токен хранится в папке настроек MSHV-IC8TEM", "令牌保存在 MSHV-IC8TEM 的设置文件夹中", "權杖保存在 MSHV-IC8TEM 的設定資料夾中", "El token se guarda en la carpeta de ajustes de MSHV-IC8TEM", "El testimoni es desa a la carpeta d'ajustos de MSHV-IC8TEM", "O token é guardado na pasta de definições do MSHV-IC8TEM", "Tokenul este păstrat în dosarul de setări MSHV-IC8TEM", "Tokenet gemmes i indstillingsmappen for MSHV-IC8TEM", "Token jest przechowywany w folderze ustawień MSHV-IC8TEM", "Le jeton est conservé dans le dossier des réglages de MSHV-IC8TEM", "O token é guardado na pasta de configurações do MSHV-IC8TEM", "Tokenet lagres i innstillingsmappen til MSHV-IC8TEM", "Il token è conservato nella cartella delle impostazioni di MSHV-IC8TEM", "Token se uchovává ve složce nastavení MSHV-IC8TEM")),
("HvClubLogDxcc", "empty answer", T(
    "празен отговор", "пустой ответ", "空响应", "空回應", "respuesta vacía", "resposta buida", "resposta vazia", "răspuns gol", "tomt svar", "pusta odpowiedź", "réponse vide", "resposta vazia", "tomt svar", "risposta vuota", "prázdná odpověď")),
("RadioAndNetW", "Club Log DXCC Status And Alerts", T(
    "Club Log: DXCC статус и сигнали", "Club Log: статус DXCC и оповещения", "Club Log DXCC 状态和提醒", "Club Log DXCC 狀態及提醒", "Club Log: estado DXCC y avisos", "Club Log: estat DXCC i avisos", "Club Log: estado DXCC e alertas", "Club Log: stare DXCC și alerte", "Club Log: DXCC-status og alarmer", "Club Log: stan DXCC i alerty", "Club Log : état DXCC et alertes", "Club Log: status DXCC e alertas", "Club Log: DXCC-status og varsler", "Club Log: stato DXCC e avvisi", "Club Log: stav DXCC a upozornění")),
# IC8TEM .40: upload queues of Club Log, QRZ Logbook and eQSL never drop a QSO in silence
("RadioAndNetW", "Too many QSOs waiting to be uploaded", T(
    "Твърде много QSO чакат качване", "Слишком много QSO ожидают загрузки", "等待上传的 QSO 太多", "等待上載的 QSO 太多",
    "Demasiados QSO esperando la subida", "Massa QSO esperant la pujada", "Demasiados QSO à espera do envio", "Prea multe QSO așteaptă încărcarea",
    "For mange QSO venter på upload", "Zbyt wiele QSO czeka na wysłanie", "Trop de QSO en attente d'envoi", "QSOs demais aguardando o envio",
    "For mange QSO venter på opplasting", "Troppi QSO in attesa di invio", "Příliš mnoho QSO čeká na odeslání")),
# IC8TEM .41: drift recovery, clock check, log copies, WAV files, rotator, settings file, crash report
(M, 'FT8 And FT4 Drift Recovery (144 MHz And Up, MadModem Method)', T(
    'Възстановяване на дрейф FT8 и FT4 (от 144 MHz, метод MadModem)', 'Восстановление дрейфа FT8 и FT4 (от 144 МГц, метод MadModem)', 'FT8 和 FT4 漂移恢复（144 MHz 及以上，MadModem 方法）', 'FT8 及 FT4 漂移恢復（144 MHz 及以上，MadModem 方法）', 'Recuperación de deriva FT8 y FT4 (desde 144 MHz, método MadModem)', 'Recuperació de deriva FT8 i FT4 (des de 144 MHz, mètode MadModem)', 'Recuperação de deriva FT8 e FT4 (desde 144 MHz, método MadModem)', 'Recuperare drift FT8 și FT4 (de la 144 MHz, metoda MadModem)', 'FT8- og FT4-driftgendannelse (fra 144 MHz, MadModem-metoden)', 'Odzyskiwanie dryfu FT8 i FT4 (od 144 MHz, metoda MadModem)', 'Récupération de la dérive FT8 et FT4 (dès 144 MHz, méthode MadModem)', 'Recuperação de deriva FT8 e FT4 (a partir de 144 MHz, método MadModem)', 'FT8- og FT4-driftgjenoppretting (fra 144 MHz, MadModem-metoden)', 'Recupero del drift FT8 e FT4 (da 144 MHz, metodo MadModem)', 'Obnova driftu FT8 a FT4 (od 144 MHz, metoda MadModem)')),
(M, 'Clock, Log Copies, WAV Files And Rotator', T(
    'Часовник, копия на дневника, WAV файлове и ротор', 'Часы, копии журнала, WAV-файлы и ротатор', '时钟、日志副本、WAV 文件和转台', '時鐘、日誌副本、WAV 檔案及轉台', 'Reloj, copias del log, archivos WAV y rotor', 'Rellotge, còpies del registre, fitxers WAV i rotor', 'Relógio, cópias do log, ficheiros WAV e rotor', 'Ceas, copii ale jurnalului, fișiere WAV și rotor', 'Ur, kopier af loggen, WAV-filer og rotor', 'Zegar, kopie dziennika, pliki WAV i rotor', 'Horloge, copies du log, fichiers WAV et rotor', 'Relógio, cópias do log, arquivos WAV e rotor', 'Klokke, kopier av loggen, WAV-filer og rotor', 'Orologio, copie del log, file WAV e rotore', 'Hodiny, kopie deníku, soubory WAV a rotátor')),
(M, 'Check The Clock (NTP) At Start And Every Hour', T(
    'Проверка на часовника (NTP) при старт и всеки час', 'Проверять часы (NTP) при запуске и каждый час', '启动时及每小时检查时钟（NTP）', '啟動時及每小時檢查時鐘（NTP）', 'Comprobar el reloj (NTP) al iniciar y cada hora', 'Comprova el rellotge (NTP) en iniciar i cada hora', 'Verificar o relógio (NTP) ao iniciar e a cada hora', 'Verifică ceasul (NTP) la pornire și la fiecare oră', 'Kontrollér uret (NTP) ved start og hver time', 'Sprawdzaj zegar (NTP) przy starcie i co godzinę', "Vérifier l'horloge (NTP) au démarrage et chaque heure", 'Verificar o relógio (NTP) ao iniciar e a cada hora', 'Kontroller klokken (NTP) ved start og hver time', "Controlla l'orologio (NTP) all'avvio e ogni ora", 'Kontrolovat hodiny (NTP) při startu a každou hodinu')),
(M, 'Check The Clock Now', T(
    'Провери часовника сега', 'Проверить часы сейчас', '立即检查时钟', '立即檢查時鐘', 'Comprobar el reloj ahora', 'Comprova el rellotge ara', 'Verificar o relógio agora', 'Verifică ceasul acum', 'Kontrollér uret nu', 'Sprawdź zegar teraz', "Vérifier l'horloge maintenant", 'Verificar o relógio agora', 'Kontroller klokken nå', "Controlla l'orologio ora", 'Zkontrolovat hodiny nyní')),
(M, 'Daily Copy Of The Log (Last 14 Days)', T(
    'Дневно копие на дневника (последните 14 дни)', 'Ежедневная копия журнала (последние 14 дней)', '每日日志副本（最近 14 天）', '每日日誌副本（最近 14 天）', 'Copia diaria del log (últimos 14 días)', 'Còpia diària del registre (últims 14 dies)', 'Cópia diária do log (últimos 14 dias)', 'Copie zilnică a jurnalului (ultimele 14 zile)', 'Daglig kopi af loggen (sidste 14 dage)', 'Dzienna kopia dziennika (ostatnie 14 dni)', 'Copie quotidienne du log (14 derniers jours)', 'Cópia diária do log (últimos 14 dias)', 'Daglig kopi av loggen (siste 14 dager)', 'Copia giornaliera del log (ultimi 14 giorni)', 'Denní kopie deníku (posledních 14 dní)')),
(M, 'Delete The RX WAV Files Older Than', T(
    'Изтрий RX WAV файловете по-стари от', 'Удалять RX WAV-файлы старше', '删除早于以下时间的接收 WAV 文件', '刪除早於以下時間的接收 WAV 檔案', 'Borrar los archivos WAV de RX con más de', 'Esborra els fitxers WAV de RX de més de', 'Apagar os ficheiros WAV de RX com mais de', 'Șterge fișierele WAV RX mai vechi de', 'Slet RX WAV-filer ældre end', 'Usuwaj pliki WAV RX starsze niż', 'Supprimer les fichiers WAV RX de plus de', 'Apagar os arquivos WAV de RX com mais de', 'Slett RX WAV-filer eldre enn', 'Cancella i file WAV RX più vecchi di', 'Mazat RX soubory WAV starší než')),
(M, 'Never (Keep Them All)', T(
    'Никога (запази всички)', 'Никогда (хранить все)', '从不（全部保留）', '從不（全部保留）', 'Nunca (conservarlos todos)', 'Mai (conservar-los tots)', 'Nunca (manter todos)', 'Niciodată (păstrează-le pe toate)', 'Aldrig (behold dem alle)', 'Nigdy (zachowaj wszystkie)', 'Jamais (tout garder)', 'Nunca (manter todos)', 'Aldri (behold alle)', 'Mai (conservali tutti)', 'Nikdy (ponechat všechny)')),
(M, '%1 Days', T(
    '%1 дни', '%1 дней', '%1 天', '%1 天', '%1 días', '%1 dies', '%1 dias', '%1 zile', '%1 dage', '%1 dni', '%1 jours', '%1 dias', '%1 dager', '%1 giorni', '%1 dní')),
(M, 'Antenna Rotator (PstRotator)', T(
    'Ротор на антената (PstRotator)', 'Ротатор антенны (PstRotator)', '天线转台（PstRotator）', '天線轉台（PstRotator）', 'Rotor de antena (PstRotator)', "Rotor d'antena (PstRotator)", 'Rotor da antena (PstRotator)', 'Rotor antenă (PstRotator)', 'Antennerotor (PstRotator)', 'Rotor anteny (PstRotator)', "Rotor d'antenne (PstRotator)", 'Rotor da antena (PstRotator)', 'Antennerotor (PstRotator)', "Rotore d'antenna (PstRotator)", 'Rotátor antény (PstRotator)')),
(M, 'Export Settings To A File', T(
    'Експорт на настройките във файл', 'Экспорт настроек в файл', '将设置导出到文件', '將設定匯出到檔案', 'Exportar los ajustes a un archivo', 'Exporta els ajustos a un fitxer', 'Exportar as definições para um ficheiro', 'Exportă setările într-un fișier', 'Eksportér indstillingerne til en fil', 'Eksportuj ustawienia do pliku', 'Exporter les réglages dans un fichier', 'Exportar as configurações para um arquivo', 'Eksporter innstillingene til en fil', 'Esporta le impostazioni in un file', 'Exportovat nastavení do souboru')),
(M, 'Import Settings From A File', T(
    'Импорт на настройките от файл', 'Импорт настроек из файла', '从文件导入设置', '從檔案匯入設定', 'Importar los ajustes desde un archivo', "Importa els ajustos d'un fitxer", 'Importar as definições de um ficheiro', 'Importă setările dintr-un fișier', 'Importér indstillinger fra en fil', 'Importuj ustawienia z pliku', "Importer les réglages d'un fichier", 'Importar as configurações de um arquivo', 'Importer innstillinger fra en fil', 'Importa le impostazioni da un file', 'Importovat nastavení ze souboru')),
(M, 'Clock', T(
    'Часовник', 'Часы', '时钟', '時鐘', 'Reloj', 'Rellotge', 'Relógio', 'Ceas', 'Ur', 'Zegar', 'Horloge', 'Relógio', 'Klokke', 'Orologio', 'Hodiny')),
(M, 'Clock of this PC compared with an NTP server (click to check now)', T(
    'Часовникът на този компютър спрямо NTP сървър (щракнете за проверка сега)', 'Часы этого ПК в сравнении с сервером NTP (щёлкните, чтобы проверить сейчас)', '本机时钟与 NTP 服务器的比较（点击立即检查）', '本機時鐘與 NTP 伺服器的比較（按下立即檢查）', 'Reloj de este PC comparado con un servidor NTP (clic para comprobar ahora)', "Rellotge d'aquest PC comparat amb un servidor NTP (clic per comprovar ara)", 'Relógio deste PC comparado com um servidor NTP (clique para verificar agora)', 'Ceasul acestui PC comparat cu un server NTP (clic pentru verificare acum)', "Denne pc's ur sammenlignet med en NTP-server (klik for at kontrollere nu)", 'Zegar tego komputera w porównaniu z serwerem NTP (kliknij, aby sprawdzić teraz)', 'Horloge de ce PC comparée à un serveur NTP (cliquer pour vérifier maintenant)', 'Relógio deste PC comparado com um servidor NTP (clique para verificar agora)', 'Klokken på denne PC-en sammenlignet med en NTP-server (klikk for å kontrollere nå)', 'Orologio di questo PC confrontato con un server NTP (clic per controllare ora)', 'Hodiny tohoto PC ve srovnání se serverem NTP (klepnutím zkontrolovat nyní)')),
(M, 'The clock of this PC is ahead by', T(
    'Часовникът на този компютър избързва с', 'Часы этого ПК спешат на', '本机时钟快了', '本機時鐘快了', 'El reloj de este PC va adelantado', "El rellotge d'aquest PC va avançat", 'O relógio deste PC está adiantado', 'Ceasul acestui PC este înainte cu', "Denne pc's ur går for hurtigt med", 'Zegar tego komputera spieszy się o', "L'horloge de ce PC avance de", 'O relógio deste PC está adiantado', 'Klokken på denne PC-en går for fort med', "L'orologio di questo PC è avanti di", 'Hodiny tohoto PC jdou napřed o')),
(M, 'The clock of this PC is behind by', T(
    'Часовникът на този компютър изостава с', 'Часы этого ПК отстают на', '本机时钟慢了', '本機時鐘慢了', 'El reloj de este PC va atrasado', "El rellotge d'aquest PC va endarrerit", 'O relógio deste PC está atrasado', 'Ceasul acestui PC este în urmă cu', "Denne pc's ur går for langsomt med", 'Zegar tego komputera spóźnia się o', "L'horloge de ce PC retarde de", 'O relógio deste PC está atrasado', 'Klokken på denne PC-en går for sakte med', "L'orologio di questo PC è indietro di", 'Hodiny tohoto PC jdou pozadu o')),
(M, 'Server', T(
    'Сървър', 'Сервер', '服务器', '伺服器', 'Servidor', 'Servidor', 'Servidor', 'Server', 'Server', 'Serwer', 'Serveur', 'Servidor', 'Server', 'Server', 'Server')),
(M, 'FT8, FT4, MSK144 and Q65 need the clock right within half a second: synchronize the clock of the PC.', T(
    'FT8, FT4, MSK144 и Q65 изискват точен часовник до половин секунда: синхронизирайте часовника на компютъра.', 'Для FT8, FT4, MSK144 и Q65 часы должны быть точны до полсекунды: синхронизируйте часы ПК.', 'FT8、FT4、MSK144 和 Q65 要求时钟误差在半秒以内：请同步电脑时钟。', 'FT8、FT4、MSK144 及 Q65 要求時鐘誤差在半秒以內：請同步電腦時鐘。', 'FT8, FT4, MSK144 y Q65 necesitan el reloj exacto a menos de medio segundo: sincronice el reloj del PC.', 'FT8, FT4, MSK144 i Q65 necessiten el rellotge exacte a menys de mig segon: sincronitzeu el rellotge del PC.', 'FT8, FT4, MSK144 e Q65 precisam do relógio certo a menos de meio segundo: sincronize o relógio do PC.', 'FT8, FT4, MSK144 și Q65 au nevoie de ceasul exact la jumătate de secundă: sincronizați ceasul PC-ului.', "FT8, FT4, MSK144 og Q65 kræver uret korrekt inden for et halvt sekund: synkroniser pc'ens ur.", 'FT8, FT4, MSK144 i Q65 wymagają zegara z dokładnością do pół sekundy: zsynchronizuj zegar komputera.', "FT8, FT4, MSK144 et Q65 demandent l'horloge juste à une demi-seconde près : synchronisez l'horloge du PC.", 'FT8, FT4, MSK144 e Q65 precisam do relógio certo a menos de meio segundo: sincronize o relógio do PC.', 'FT8, FT4, MSK144 og Q65 krever klokken riktig innen et halvt sekund: synkroniser klokken på PC-en.', "FT8, FT4, MSK144 e Q65 richiedono l'orologio giusto entro mezzo secondo: sincronizzate l'orologio del PC.", 'FT8, FT4, MSK144 a Q65 vyžadují hodiny přesné na půl sekundy: synchronizujte hodiny PC.')),
(M, 'no NTP', T(
    'няма NTP', 'нет NTP', '无 NTP', '無 NTP', 'sin NTP', 'sense NTP', 'sem NTP', 'fără NTP', 'ingen NTP', 'brak NTP', 'pas de NTP', 'sem NTP', 'ingen NTP', 'nessun NTP', 'bez NTP')),
(M, 'No NTP server answered (UDP port 123 closed?).', T(
    'Нито един NTP сървър не отговори (затворен UDP порт 123?).', 'Ни один сервер NTP не ответил (закрыт UDP-порт 123?).', '没有 NTP 服务器响应（UDP 端口 123 被关闭？）。', '沒有 NTP 伺服器回應（UDP 連接埠 123 被關閉？）。', 'Ningún servidor NTP respondió (¿puerto UDP 123 cerrado?).', 'Cap servidor NTP no ha respost (port UDP 123 tancat?).', 'Nenhum servidor NTP respondeu (porta UDP 123 fechada?).', 'Niciun server NTP nu a răspuns (portul UDP 123 închis?).', 'Ingen NTP-server svarede (UDP-port 123 lukket?).', 'Żaden serwer NTP nie odpowiedział (port UDP 123 zamknięty?).', "Aucun serveur NTP n'a répondu (port UDP 123 fermé ?).", 'Nenhum servidor NTP respondeu (porta UDP 123 fechada?).', 'Ingen NTP-server svarte (UDP-port 123 stengt?).', 'Nessun server NTP ha risposto (porta UDP 123 chiusa?).', 'Žádný server NTP neodpověděl (port UDP 123 zavřený?).')),
(M, 'Median DT of the last decodes', T(
    'Медиана на DT на последните декодирания', 'Медиана DT последних декодирований', '最近解码的 DT 中位数', '最近解碼的 DT 中位數', 'Mediana de DT de las últimas decodificaciones', 'Mediana de DT de les darreres descodificacions', 'Mediana do DT das últimas descodificações', 'Mediana DT a ultimelor decodări', 'Median-DT for de seneste afkodninger', 'Mediana DT ostatnich dekodowań', 'DT médian des derniers décodages', 'Mediana do DT das últimas decodificações', 'Median-DT for de siste dekodingene', 'DT mediano delle ultime decodifiche', 'Medián DT posledních dekódování')),
(M, 'Click to check now', T(
    'Щракнете за проверка сега', 'Щёлкните, чтобы проверить сейчас', '点击立即检查', '按下立即檢查', 'Clic para comprobar ahora', 'Feu clic per comprovar ara', 'Clique para verificar agora', 'Clic pentru verificare acum', 'Klik for at kontrollere nu', 'Kliknij, aby sprawdzić teraz', 'Cliquer pour vérifier maintenant', 'Clique para verificar agora', 'Klikk for å kontrollere nå', 'Clic per controllare ora', 'Klepnutím zkontrolovat nyní')),
(M, 'MSHV settings', T(
    'Настройки на MSHV', 'Настройки MSHV', 'MSHV 设置', 'MSHV 設定', 'Ajustes de MSHV', 'Ajustos de MSHV', 'Definições do MSHV', 'Setări MSHV', 'MSHV-indstillinger', 'Ustawienia MSHV', 'Réglages MSHV', 'Configurações do MSHV', 'MSHV-innstillinger', 'Impostazioni MSHV', 'Nastavení MSHV')),
(M, 'The settings were not saved', T(
    'Настройките не бяха записани', 'Настройки не сохранены', '设置未保存', '設定未儲存', 'No se guardaron los ajustes', "No s'han desat els ajustos", 'As definições não foram guardadas', 'Setările nu au fost salvate', 'Indstillingerne blev ikke gemt', 'Ustawienia nie zostały zapisane', "Les réglages n'ont pas été enregistrés", 'As configurações não foram salvas', 'Innstillingene ble ikke lagret', 'Le impostazioni non sono state salvate', 'Nastavení nebylo uloženo')),
(M, 'settings files saved in', T(
    'файла с настройки записани в', 'файлов настроек сохранено в', '个设置文件已保存到', '個設定檔已儲存到', 'archivos de ajustes guardados en', "fitxers d'ajustos desats a", 'ficheiros de definições guardados em', 'fișiere de setări salvate în', 'indstillingsfiler gemt i', 'plików ustawień zapisano w', 'fichiers de réglages enregistrés dans', 'arquivos de configurações salvos em', 'innstillingsfiler lagret i', 'file di impostazioni salvati in', 'souborů nastavení uloženo do')),
(M, 'The log is not in this file: copy the log folder or export the log in ADIF.', T(
    'Дневникът не е в този файл: копирайте папката log или експортирайте дневника в ADIF.', 'Журнала нет в этом файле: скопируйте папку log или экспортируйте журнал в ADIF.', '此文件不包含日志：请复制 log 文件夹或将日志导出为 ADIF。', '此檔案不包含日誌：請複製 log 資料夾或將日誌匯出為 ADIF。', 'El log no está en este archivo: copie la carpeta log o exporte el log en ADIF.', 'El registre no és en aquest fitxer: copieu la carpeta log o exporteu el registre en ADIF.', 'O log não está neste ficheiro: copie a pasta log ou exporte o log em ADIF.', 'Jurnalul nu este în acest fișier: copiați dosarul log sau exportați jurnalul în ADIF.', 'Loggen er ikke i denne fil: kopiér log-mappen eller eksportér loggen i ADIF.', 'Dziennika nie ma w tym pliku: skopiuj folder log lub wyeksportuj dziennik do ADIF.', "Le log n'est pas dans ce fichier : copiez le dossier log ou exportez le log en ADIF.", 'O log não está neste arquivo: copie a pasta log ou exporte o log em ADIF.', 'Loggen er ikke i denne filen: kopier log-mappen eller eksporter loggen i ADIF.', 'Il log non è in questo file: copiate la cartella log o esportate il log in ADIF.', 'Deník není v tomto souboru: zkopírujte složku log nebo exportujte deník do ADIF.')),
(M, 'The settings were not imported', T(
    'Настройките не бяха импортирани', 'Настройки не импортированы', '设置未导入', '設定未匯入', 'No se importaron los ajustes', "No s'han importat els ajustos", 'As definições não foram importadas', 'Setările nu au fost importate', 'Indstillingerne blev ikke importeret', 'Ustawienia nie zostały zaimportowane', "Les réglages n'ont pas été importés", 'As configurações não foram importadas', 'Innstillingene ble ikke importert', 'Le impostazioni non sono state importate', 'Nastavení nebylo importováno')),
(M, 'settings files read from', T(
    'файла с настройки прочетени от', 'файлов настроек прочитано из', '个设置文件读取自', '個設定檔讀取自', 'archivos de ajustes leídos de', "fitxers d'ajustos llegits de", 'ficheiros de definições lidos de', 'fișiere de setări citite din', 'indstillingsfiler læst fra', 'plików ustawień odczytano z', 'fichiers de réglages lus de', 'arquivos de configurações lidos de', 'innstillingsfiler lest fra', 'file di impostazioni letti da', 'souborů nastavení načteno z')),
(M, 'They will be used at the next start of MSHV; the present settings will be kept in a backup folder.', T(
    'Те ще се използват при следващото стартиране на MSHV; сегашните настройки ще се запазят в резервна папка.', 'Они будут применены при следующем запуске MSHV; текущие настройки сохранятся в резервной папке.', '它们将在下次启动 MSHV 时使用；当前设置将保存在备份文件夹中。', '它們將在下次啟動 MSHV 時使用；目前設定將保存在備份資料夾中。', 'Se usarán en el próximo inicio de MSHV; los ajustes actuales se guardarán en una carpeta de copia.', "S'usaran en el proper inici de MSHV; els ajustos actuals es desaran en una carpeta de còpia.", 'Serão usadas no próximo arranque do MSHV; as definições atuais ficam numa pasta de cópia.', 'Vor fi folosite la următoarea pornire a MSHV; setările actuale vor fi păstrate într-un dosar de rezervă.', 'De bruges ved næste start af MSHV; de nuværende indstillinger gemmes i en backupmappe.', 'Zostaną użyte przy następnym uruchomieniu MSHV; obecne ustawienia zostaną zachowane w folderze kopii.', 'Ils seront utilisés au prochain démarrage de MSHV ; les réglages actuels seront gardés dans un dossier de sauvegarde.', 'Serão usadas na próxima inicialização do MSHV; as configurações atuais ficam numa pasta de backup.', 'De brukes ved neste start av MSHV; de nåværende innstillingene tas vare på i en sikkerhetsmappe.', 'Saranno usate al prossimo avvio di MSHV; le impostazioni attuali saranno conservate in una cartella di backup.', 'Použijí se při příštím spuštění MSHV; současné nastavení zůstane v záložní složce.')),
(M, 'Close MSHV and start it again.', T(
    'Затворете MSHV и го стартирайте отново.', 'Закройте MSHV и запустите его снова.', '请关闭 MSHV 并重新启动。', '請關閉 MSHV 並重新啟動。', 'Cierre MSHV y vuelva a iniciarlo.', 'Tanqueu MSHV i torneu-lo a iniciar.', 'Feche o MSHV e inicie-o de novo.', 'Închideți MSHV și porniți-l din nou.', 'Luk MSHV og start det igen.', 'Zamknij MSHV i uruchom go ponownie.', 'Fermez MSHV et relancez-le.', 'Feche o MSHV e inicie-o novamente.', 'Lukk MSHV og start det på nytt.', 'Chiudete MSHV e riavviatelo.', 'Zavřete MSHV a spusťte jej znovu.')),
(M, 'Settings imported from', T(
    'Настройките са импортирани от', 'Настройки импортированы из', '设置导入自', '設定匯入自', 'Ajustes importados de', 'Ajustos importats de', 'Definições importadas de', 'Setări importate din', 'Indstillinger importeret fra', 'Ustawienia zaimportowane z', 'Réglages importés de', 'Configurações importadas de', 'Innstillinger importert fra', 'Impostazioni importate da', 'Nastavení importováno z')),
(M, 'The previous settings are in', T(
    'Предишните настройки са в', 'Прежние настройки находятся в', '之前的设置位于', '之前的設定位於', 'Los ajustes anteriores están en', 'Els ajustos anteriors són a', 'As definições anteriores estão em', 'Setările anterioare sunt în', 'De tidligere indstillinger er i', 'Poprzednie ustawienia są w', 'Les réglages précédents sont dans', 'As configurações anteriores estão em', 'De tidligere innstillingene er i', 'Le impostazioni precedenti sono in', 'Předchozí nastavení je v')),
(M, 'MSHV closed unexpectedly the last time it was used.', T(
    'MSHV се затвори неочаквано при последното използване.', 'MSHV неожиданно закрылся при последнем использовании.', 'MSHV 上次使用时意外关闭。', 'MSHV 上次使用時意外關閉。', 'MSHV se cerró inesperadamente la última vez que se usó.', "MSHV es va tancar inesperadament l'última vegada que es va fer servir.", 'O MSHV fechou inesperadamente da última vez que foi usado.', 'MSHV s-a închis neașteptat ultima dată când a fost folosit.', 'MSHV lukkede uventet sidste gang, det blev brugt.', 'MSHV zamknął się nieoczekiwanie przy ostatnim użyciu.', "MSHV s'est fermé de façon inattendue lors de sa dernière utilisation.", 'O MSHV fechou inesperadamente da última vez que foi usado.', 'MSHV ble lukket uventet sist det ble brukt.', "MSHV si è chiuso in modo imprevisto l'ultima volta che è stato usato.", 'MSHV se při posledním použití neočekávaně zavřel.')),
(M, 'A report was saved in:', T(
    'Беше записан доклад в:', 'Отчёт сохранён в:', '报告已保存到：', '報告已儲存到：', 'Se guardó un informe en:', "S'ha desat un informe a:", 'Foi guardado um relatório em:', 'Un raport a fost salvat în:', 'En rapport blev gemt i:', 'Raport zapisano w:', 'Un rapport a été enregistré dans :', 'Um relatório foi salvo em:', 'En rapport ble lagret i:', 'È stato salvato un rapporto in:', 'Zpráva byla uložena do:')),
(M, 'You can send it to IC8TEM with a few words on what you were doing.', T(
    'Можете да го изпратите на IC8TEM с няколко думи какво правехте.', 'Вы можете отправить его IC8TEM с парой слов о том, что вы делали.', '您可以将其发送给 IC8TEM，并简述当时的操作。', '您可以將其傳送給 IC8TEM，並簡述當時的操作。', 'Puede enviarlo a IC8TEM con unas palabras sobre lo que estaba haciendo.', 'Podeu enviar-lo a IC8TEM amb unes paraules sobre què estàveu fent.', 'Pode enviá-lo a IC8TEM com algumas palavras sobre o que estava a fazer.', 'Îl puteți trimite lui IC8TEM cu câteva cuvinte despre ce făceați.', 'Du kan sende den til IC8TEM med et par ord om, hvad du lavede.', 'Możesz wysłać go do IC8TEM z kilkoma słowami o tym, co robiłeś.', "Vous pouvez l'envoyer à IC8TEM avec quelques mots sur ce que vous faisiez.", 'Você pode enviá-lo a IC8TEM com algumas palavras sobre o que estava fazendo.', 'Du kan sende den til IC8TEM med noen ord om hva du gjorde.', 'Potete inviarlo a IC8TEM con due parole su cosa stavate facendo.', 'Můžete ji poslat IC8TEM s několika slovy o tom, co jste dělali.')),
(M, 'Open The Folder', T(
    'Отвори папката', 'Открыть папку', '打开文件夹', '開啟資料夾', 'Abrir la carpeta', 'Obre la carpeta', 'Abrir a pasta', 'Deschide dosarul', 'Åbn mappen', 'Otwórz folder', 'Ouvrir le dossier', 'Abrir a pasta', 'Åpne mappen', 'Apri la cartella', 'Otevřít složku')),
(TX, 'TURN', T(
    'ЗАВЪРТИ', 'ПОВЕРНУТЬ', '转动', '轉動', 'GIRAR', 'GIRA', 'RODAR', 'ROTEȘTE', 'DREJ', 'OBRÓĆ', 'TOURNER', 'GIRAR', 'DREI', 'RUOTA', 'OTOČIT')),
(TX, 'Turn the antenna with PstRotator', T(
    'Завърти антената с PstRotator', 'Повернуть антенну через PstRotator', '用 PstRotator 转动天线', '用 PstRotator 轉動天線', 'Girar la antena con PstRotator', "Gira l'antena amb PstRotator", 'Rodar a antena com o PstRotator', 'Rotește antena cu PstRotator', 'Drej antennen med PstRotator', 'Obróć antenę przez PstRotator', "Tourner l'antenne avec PstRotator", 'Girar a antena com o PstRotator', 'Drei antennen med PstRotator', "Ruota l'antenna con PstRotator", 'Otočit anténu pomocí PstRotator')),
(TX, 'No azimuth: enter the locator of the DX.', T(
    'Няма азимут: въведете локатора на DX.', 'Нет азимута: введите локатор DX.', '没有方位角：请输入 DX 的网格定位。', '沒有方位角：請輸入 DX 的網格定位。', 'Sin azimut: introduzca el locator del DX.', 'Sense azimut: introduïu el locator del DX.', 'Sem azimute: introduza o locator do DX.', 'Fără azimut: introduceți locatorul DX-ului.', "Ingen azimut: indtast DX'ens lokator.", 'Brak azymutu: wpisz lokator DX.', "Pas d'azimut : entrez le locator du DX.", 'Sem azimute: informe o locator do DX.', 'Ingen asimut: skriv inn DX-ens lokator.', 'Nessun azimut: inserite il locatore del DX.', 'Bez azimutu: zadejte lokátor DX.')),
(TX, 'Last sent', T(
    'Последно изпратено', 'Последнее отправлено', '最后发送', '最後傳送', 'Último enviado', 'Últim enviat', 'Último enviado', 'Ultimul trimis', 'Sidst sendt', 'Ostatnio wysłano', 'Dernier envoyé', 'Último enviado', 'Sist sendt', 'Ultimo inviato', 'Naposledy odesláno')),
(TX, 'Antenna Rotator (PstRotator)', T(
    'Ротор на антената (PstRotator)', 'Ротатор антенны (PstRotator)', '天线转台（PstRotator）', '天線轉台（PstRotator）', 'Rotor de antena (PstRotator)', "Rotor d'antena (PstRotator)", 'Rotor da antena (PstRotator)', 'Rotor antenă (PstRotator)', 'Antennerotor (PstRotator)', 'Rotor anteny (PstRotator)', "Rotor d'antenne (PstRotator)", 'Rotor da antena (PstRotator)', 'Antennerotor (PstRotator)', "Rotore d'antenna (PstRotator)", 'Rotátor antény (PstRotator)')),
(TX, 'MSHV sends the azimuth to PstRotator by UDP. In PstRotator enable the same protocol: N1MM+ (Communication > N1MM+ Rotor, port 12040) or UDP Control (port 12000).', T(
    'MSHV изпраща азимута към PstRotator по UDP. В PstRotator включете същия протокол: N1MM+ (Communication > N1MM+ Rotor, порт 12040) или UDP Control (порт 12000).', 'MSHV отправляет азимут в PstRotator по UDP. В PstRotator включите тот же протокол: N1MM+ (Communication > N1MM+ Rotor, порт 12040) или UDP Control (порт 12000).', 'MSHV 通过 UDP 将方位角发送给 PstRotator。请在 PstRotator 中启用相同的协议：N1MM+（Communication > N1MM+ Rotor，端口 12040）或 UDP Control（端口 12000）。', 'MSHV 透過 UDP 將方位角傳送給 PstRotator。請在 PstRotator 中啟用相同的協定：N1MM+（Communication > N1MM+ Rotor，連接埠 12040）或 UDP Control（連接埠 12000）。', 'MSHV envía el azimut a PstRotator por UDP. En PstRotator active el mismo protocolo: N1MM+ (Communication > N1MM+ Rotor, puerto 12040) o UDP Control (puerto 12000).', "MSHV envia l'azimut a PstRotator per UDP. A PstRotator activeu el mateix protocol: N1MM+ (Communication > N1MM+ Rotor, port 12040) o UDP Control (port 12000).", 'O MSHV envia o azimute ao PstRotator por UDP. No PstRotator ative o mesmo protocolo: N1MM+ (Communication > N1MM+ Rotor, porta 12040) ou UDP Control (porta 12000).', 'MSHV trimite azimutul către PstRotator prin UDP. În PstRotator activați același protocol: N1MM+ (Communication > N1MM+ Rotor, port 12040) sau UDP Control (port 12000).', 'MSHV sender azimut til PstRotator via UDP. Aktivér samme protokol i PstRotator: N1MM+ (Communication > N1MM+ Rotor, port 12040) eller UDP Control (port 12000).', 'MSHV wysyła azymut do PstRotator przez UDP. W PstRotator włącz ten sam protokół: N1MM+ (Communication > N1MM+ Rotor, port 12040) lub UDP Control (port 12000).', "MSHV envoie l'azimut à PstRotator par UDP. Dans PstRotator activez le même protocole : N1MM+ (Communication > N1MM+ Rotor, port 12040) ou UDP Control (port 12000).", 'O MSHV envia o azimute ao PstRotator por UDP. No PstRotator ative o mesmo protocolo: N1MM+ (Communication > N1MM+ Rotor, porta 12040) ou UDP Control (porta 12000).', 'MSHV sender asimut til PstRotator via UDP. Slå på samme protokoll i PstRotator: N1MM+ (Communication > N1MM+ Rotor, port 12040) eller UDP Control (port 12000).', "MSHV invia l'azimut a PstRotator via UDP. In PstRotator abilitate lo stesso protocollo: N1MM+ (Communication > N1MM+ Rotor, porta 12040) o UDP Control (porta 12000).", 'MSHV posílá azimut do PstRotator přes UDP. V PstRotator zapněte stejný protokol: N1MM+ (Communication > N1MM+ Rotor, port 12040) nebo UDP Control (port 12000).')),
(TX, 'Use the rotator', T(
    'Използвай ротора', 'Использовать ротатор', '使用转台', '使用轉台', 'Usar el rotor', 'Fes servir el rotor', 'Usar o rotor', 'Folosește rotorul', 'Brug rotoren', 'Używaj rotora', 'Utiliser le rotor', 'Usar o rotor', 'Bruk rotoren', 'Usa il rotore', 'Používat rotátor')),
(TX, 'Optional (N1MM+ protocol)', T(
    'По избор (протокол N1MM+)', 'Необязательно (протокол N1MM+)', '可选（N1MM+ 协议）', '可選（N1MM+ 協定）', 'Opcional (protocolo N1MM+)', 'Opcional (protocol N1MM+)', 'Opcional (protocolo N1MM+)', 'Opțional (protocol N1MM+)', 'Valgfrit (N1MM+-protokol)', 'Opcjonalnie (protokół N1MM+)', 'Facultatif (protocole N1MM+)', 'Opcional (protocolo N1MM+)', 'Valgfritt (N1MM+-protokoll)', 'Facoltativo (protocollo N1MM+)', 'Volitelné (protokol N1MM+)')),
(TX, 'Azimuth of the DX', T(
    'Азимут на DX', 'Азимут DX', 'DX 的方位角', 'DX 的方位角', 'Azimut del DX', 'Azimut del DX', 'Azimute do DX', 'Azimutul DX-ului', "DX'ens azimut", 'Azymut DX', 'Azimut du DX', 'Azimute do DX', 'DX-ens asimut', 'Azimut del DX', 'Azimut DX')),
(TX, 'Meteor scatter hot spot', T(
    'Гореща точка за meteor scatter', 'Горячая точка meteor scatter', '流星散射热点', '流星散射熱點', 'Punto caliente de meteor scatter', 'Punt calent de meteor scatter', 'Ponto quente de meteor scatter', 'Punct fierbinte meteor scatter', 'Meteor scatter hot spot', 'Gorący punkt meteor scatter', 'Point chaud meteor scatter', 'Ponto quente de meteor scatter', 'Meteor scatter hot spot', 'Hot spot meteor scatter', 'Hot spot meteor scatter')),
(TX, 'Turn when transmitting to a new DX', T(
    'Завърти при предаване към нов DX', 'Поворачивать при передаче новому DX', '向新的 DX 发射时转动', '向新的 DX 發射時轉動', 'Girar al transmitir a un DX nuevo', 'Gira en transmetre a un DX nou', 'Rodar ao transmitir para um DX novo', 'Rotește la emisia către un DX nou', 'Drej ved sending til en ny DX', 'Obracaj przy nadawaniu do nowego DX', 'Tourner en émettant vers un nouveau DX', 'Girar ao transmitir para um DX novo', 'Drei ved sending til en ny DX', 'Ruota quando si trasmette a un nuovo DX', 'Otočit při vysílání novému DX')),
(TX, 'Protocol', T(
    'Протокол', 'Протокол', '协议', '協定', 'Protocolo', 'Protocol', 'Protocolo', 'Protocol', 'Protokol', 'Protokół', 'Protocole', 'Protocolo', 'Protokoll', 'Protocollo', 'Protokol')),
(TX, 'PstRotator address', T(
    'Адрес на PstRotator', 'Адрес PstRotator', 'PstRotator 地址', 'PstRotator 位址', 'Dirección de PstRotator', 'Adreça de PstRotator', 'Endereço do PstRotator', 'Adresa PstRotator', 'PstRotator-adresse', 'Adres PstRotator', 'Adresse de PstRotator', 'Endereço do PstRotator', 'PstRotator-adresse', 'Indirizzo di PstRotator', 'Adresa PstRotator')),
(TX, 'UDP port', T(
    'UDP порт', 'UDP-порт', 'UDP 端口', 'UDP 連接埠', 'Puerto UDP', 'Port UDP', 'Porta UDP', 'Port UDP', 'UDP-port', 'Port UDP', 'Port UDP', 'Porta UDP', 'UDP-port', 'Porta UDP', 'Port UDP')),
(TX, 'Rotor name', T(
    'Име на ротора', 'Имя ротатора', '转台名称', '轉台名稱', 'Nombre del rotor', 'Nom del rotor', 'Nome do rotor', 'Numele rotorului', 'Rotornavn', 'Nazwa rotora', 'Nom du rotor', 'Nome do rotor', 'Rotornavn', 'Nome del rotore', 'Název rotátoru')),
(TX, 'Turn towards', T(
    'Завърти към', 'Поворачивать на', '转向', '轉向', 'Girar hacia', 'Gira cap a', 'Rodar para', 'Rotește spre', 'Drej mod', 'Obracaj na', 'Tourner vers', 'Girar para', 'Drei mot', 'Ruota verso', 'Otáčet na')),
(TX, 'Extra offset', T(
    'Допълнително отместване', 'Дополнительное смещение', '额外偏移', '額外偏移', 'Desplazamiento adicional', 'Desplaçament addicional', 'Desvio adicional', 'Decalaj suplimentar', 'Ekstra forskydning', 'Dodatkowe przesunięcie', 'Décalage supplémentaire', 'Desvio adicional', 'Ekstra forskyvning', 'Offset aggiuntivo', 'Dodatečný posun')),
(TX, 'Unknown host', T(
    'Неизвестен хост', 'Неизвестный узел', '未知主机', '未知主機', 'Host desconocido', 'Amfitrió desconegut', 'Anfitrião desconhecido', 'Gazdă necunoscută', 'Ukendt vært', 'Nieznany host', 'Hôte inconnu', 'Host desconhecido', 'Ukjent vert', 'Host sconosciuto', 'Neznámý hostitel')),
]
