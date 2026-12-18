
|**Этап**|**Тип события**|**Название**|**Продюсер**|**Консьюмеры**|
|--|--|--|--|--|
|Создание нового заказа покупателем|	domain|	OrderCreated|	Order Service|	Inventory Service, Cart Service, Notification Service|
|Успешное резервирование товаров на складе|	domain|	StockReserved|	Inventory Service|	Order Service, Payment Service, Catalog Service|
|Ошибка резервирования (товара нет в наличии)|	failure|	StockReservationFailed|	Inventory Service|	Order Service, Notification Service|
|Успешная оплата заказа|	domain|	PaymentSucceeded|	Payment Service|	Order Service, Delivery Service, Notification Service|
|Ошибка оплаты (недостаточно средств / таймаут)|	failure|	PaymentFailed|	Payment Service|	Order Service, Inventory Service, Notification Service|
|Снятие резерва товаров со склада (компенсация)|	compensation|	StockReservationCancelled|	Inventory Service|	Catalog Service|
|Успешное создание заявки в службе доставки|	domain|	DeliveryCreated|	Delivery Service|	Order Service, Notification Service|
|Ошибка создания заявки на доставку|	failure|	DeliveryCreationFailed|	Delivery Service|	Order Service, Payment Service, Inventory Service, Notification Service|
|Успешный возврат денежных средств покупателю|	compensation|	RefundSucceeded|	Payment Service|	Order Service, Notification Service|
|Отмена заказа в системе|	compensation|	OrderCancelled|	Order Service|	Notification Service|
