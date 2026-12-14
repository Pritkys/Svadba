/**
 * КОНФИГУРАЦИЯ СВАДЕБНОГО ПРИГЛАШЕНИЯ
 * Светлана & Дмитрий
 */

window.WEDDING_CONFIG = {
  couple: {
    bride: "Светлана",
    groom: "Дмитрий",
    monogram: "С | Д",
    title: "Светлана & Дмитрий"
  },

  // Дата свадьбы: 08.07.2027
  date: {
    day: "08",
    month: "07",
    year: "27",
    fullDateText: "08 июля 2027",
    deadlineRsvpText: "1 июня" // Дедлайн заполнения анкеты по ТЗ
  },

  // Площадка «ИВА» в Омске
  venue: {
    name: "Банкетный зал «Ива»",
    city: "г. Омск",
    address: "набережная Тухачевского, 1а/1",
    description: "Панорамный зал и терраса на берегу Иртыша"
  },

  // Контакты
  contacts: {
    intro: "По всем вопросам, связанным с мероприятием, вы можете обратиться к нам:",
    names: "СВЕТЛАНА И ДМИТРИЙ",
    phones: [
      { name: "Светлана", number: "+7 (908) 798-73-77", raw: "+79087987377" },
      { name: "Дмитрий", number: "+7 (983) 527-08-13", raw: "+79835270813" }
    ]
  },

  // Дресс-код: цвета (позже обновим по вашему списку)
  dressCode: {
    text: "Мы очень ждём и готовимся к нашему незабываемому дню! Поддержите нас Вашими улыбками и объятиями, а также красивыми нарядами.",
    colors: [
      { name: "Шоколадный", hex: "#412d22" },
      { name: "Голубой", hex: "#a5caff" },
      { name: "Песочный", hex: "#c9b197" }
    ]
  },

  // Тайминг
  timing: [
    { time: "15:00", title: "Сбор гостей", desc: "Обнимаемся, пьём игристое и настраиваемся на праздник" },
    { time: "16:00", title: "Церемония", desc: "Время для теплых слов, нежности и слёз счастья" },
    { time: "17:00", title: "Банкет", desc: "Празднуем, танцуем, смеёмся и делимся теплом." },
    { time: "—:—", title: "Завершение вечера", desc: "Неизвестно..." }
  ],

  // НАСТРОЙКА GOOGLE ТАБЛИЦЫ:
  // Когда создадите Google Apps Script (инструкция ниже в чате), вставьте сюда ссылку Webhook:
  rsvpNotifications: {
    useGoogleSheets: true,
    googleScriptUrl: "https://script.google.com/macros/s/AKfycbwtK95wsFgyH7wnyuvhR6rLQ-3VJRADpV6KuNFKfN1-XlE7MO1o3v68kcjM0_fy4JE8/exec",    // ссылка вида https://script.google.com/macros/s/AKfycb.../exec

    useTelegram: false,
    telegramBotToken: "",
    telegramChatId: ""
  }
};
