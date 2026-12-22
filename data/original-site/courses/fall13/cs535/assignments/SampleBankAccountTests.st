<?xml version="1.0"?>

<st-source>
<time-stamp>From VisualWorks® Personal Use Edition, 7.9.1 of October 18, 2012 on November 12, 2013 at 1:12:39 PM</time-stamp>


<class>
<name>BankAccountSampleTests</name>
<environment>Smalltalk</environment>
<super>SUnit.TestCase</super>
<private>false</private>
<indexed-type>none</indexed-type>
<inst-vars></inst-vars>
<class-inst-vars></class-inst-vars>
<imports></imports>
<category></category>
<attributes>
<package>(none)</package>
</attributes>
</class>

<methods>
<class-id>BankAccountSampleTests</class-id> <category>initialize-release</category>

<body package="(none)" selector="tearDown">tearDown

	self dataFiles do: 
			[:each |
			| file |
			file := each asFilename.
			file exists ifTrue: [file delete]]</body>
</methods>

<methods>
<class-id>BankAccountSampleTests</class-id> <category>tests</category>

<body package="(none)" selector="testCashDepositsWithdrawals">testCashDepositsWithdrawals

	| account |
	self createFile: 'cashDepositsWithdrawals'.
	account := BankAccount fromFile: 'cashDepositsWithdrawals'.
	self
		assert: (account balanceIn: -3 days) = '10.00' asCurrency;
		assert: (account balanceIn: -2 days) = '40.00' asCurrency;
		assert: (account balanceIn: -1 days) = '25.00' asCurrency</body>

<body package="(none)" selector="testCashDepositsWithdrawalsWrongOrder">testCashDepositsWithdrawalsWrongOrder

	| account |
	self createFile: 'wrongOrder'.
	account := BankAccount fromFile: 'wrongOrder'.
	self
		assert: (account balanceIn: -3 days) = '10.00' asCurrency;
		assert: (account balanceIn: -2 days) = '40.00' asCurrency;
		assert: (account balanceIn: -1 days) = '25.00' asCurrency;
		assert: account balance = '25.00' asCurrency.
	self
		assert: (account availableBalanceIn: -3 days) = '10.00' asCurrency;
		assert: (account availableBalanceIn: -2 days) = '40.00' asCurrency;
		assert: (account availableBalanceIn: -1 days) = '25.00' asCurrency;
		assert: account availableBalance = '25.00' asCurrency</body>

<body package="(none)" selector="testCheckDeposits">testCheckDeposits

	| account |
	self createFile: 'checkDeposits'.
	account := BankAccount fromFile: 'checkDeposits'.
	self
		assert: (account balanceIn: -15 days) = 100 asCurrency;
		assert: (account balanceIn: -9 days) = 110 asCurrency;
		assert: (account balanceIn: -6 days + 1 minutes) = 130 asCurrency;
		assert: (account balanceIn: -5 days + 1 minutes) = 160 asCurrency;
		assert: account balance = 145 asCurrency.
	self
		assert: (account availableBalanceIn: -15 days) = 100 asCurrency;
		assert: (account availableBalanceIn: -9 days) = 100 asCurrency;
		assert: (account availableBalanceIn: -8 days) = 110 asCurrency;
		assert: (account availableBalanceIn: -6 days + 1 minutes) = 110 asCurrency;
		assert: (account availableBalanceIn: -5 days + 1 minutes) = 140 asCurrency;
		assert: (account availableBalanceIn: -4 days + 1 minutes) = 125 asCurrency;
		assert: account availableBalance = 145 asCurrency</body>

<body package="(none)" selector="testFutureAction">testFutureAction

	| account |
	self createFile: 'futureAction'.
	account := BankAccount fromFile: 'futureAction'.
	self
		assert: (account balanceIn: -5 days) = 100 asCurrency;
		assert: (account balanceIn: -2 days) = 120 asCurrency;
		assert: (account balanceIn: -1 days + 1 minutes) = 105 asCurrency;
		assert: (account balanceIn: 5 days ) = 105 asCurrency;
		assert: account balance = 105 asCurrency.
	self
		assert: (account availableBalanceIn: -5 days) = 100 asCurrency;
		assert: (account availableBalanceIn: -2 days) = 100 asCurrency;
		assert: (account availableBalanceIn: -1 days - 1 minutes) = 100 asCurrency;
		assert: (account availableBalanceIn: -1 days) = 85 asCurrency;
		assert: (account availableBalanceIn: 1 days + 1 minutes) = 105 asCurrency;
		assert: account availableBalance = 85 asCurrency</body>

<body package="(none)" selector="testSimpleCreate">testSimpleCreate

	| account |
	self createFile: 'simpleCreate'.
	account := BankAccount fromFile: 'simpleCreate'.
	self
		assert: account balance = '10.00' asCurrency;
		assert: account availableBalance = '10.00' asCurrency</body>

<body package="(none)" selector="testTwoAccounts">testTwoAccounts

	| simpleAccount cashAccount |
	self createFile: 'simpleCreate'.
	self createFile: 'cashDepositsWithdrawals'.
	simpleAccount := BankAccount fromFile: 'simpleCreate'.
	cashAccount := BankAccount fromFile: 'cashDepositsWithdrawals'.
	self
		assert: simpleAccount balance = '10.00' asCurrency;
		assert: simpleAccount availableBalance = '10.00' asCurrency.
	self
		assert: (cashAccount balanceIn: -3 days) = '10.00' asCurrency;
		assert: (cashAccount balanceIn: -2 days) = '40.00' asCurrency;
		assert: (cashAccount balanceIn: -1 days) = '25.00' asCurrency;
		assert: cashAccount balance = '25.00' asCurrency</body>
</methods>

<methods>
<class-id>BankAccountSampleTests</class-id> <category>test data</category>

<body package="(none)" selector="cashDepositsWithdrawals">cashDepositsWithdrawals
	"The \ characters are converted to tabs when data is written to file"
	
	^'1\',  (self today - 3 days) printString ,' \NewAccount\Roger Whitney\Normal \$10.00
3\',  (self today - 2 days) printString ,'\Deposit\Cash\$30.00
4\',  (self today - 1 days) printString ,'\Withdrawal\$15.00'.</body>

<body package="(none)" selector="checkDeposits">checkDeposits
	"The \ characters are converted to tabs when data is written to file"
	
	^'9\',  (self today - 15 days) printString ,' \NewAccount\Roger Whitney\Normal \$100.00
5\',  (self today - 10 days) printString ,' \Deposit\Check\2\$10.00
2\',   (self today - 6 days) printString ,'\Deposit\Check\5\$20.00
7\',  (self today - 5 days) printString ,'\Deposit\Cash\$30.00
4\',  (self today - 4 days) printString ,'\Withdrawal\$15.00'.</body>

<body package="(none)" selector="dataFiles">dataFiles

	^#( 'simpleCreate' 'cashDepositsWithdrawals' 'wrongOrder' 'checkDeposits' 'futureAction')</body>

<body package="(none)" selector="futureAction">futureAction
	"The \ characters are converted to tabs when data is written to file"

	^'9\',  (self today - 5 days) printString ,' \NewAccount\Roger Whitney\Normal \$100.00
2\',   (self today - 2 days) printString ,'\Deposit\Check\3\$20.00
4\',  (self today - 1 days) printString ,'\Withdrawal\$15.00'.</body>

<body package="(none)" selector="simpleCreate">simpleCreate

	^'1\' , (self today - 2 days) printString
		, '\NewAccount\Roger Whitney\Normal\$10.00' replaceAll: $\
			with: Character tab</body>

<body package="(none)" selector="wrongOrder">wrongOrder
	"The \ characters are converted to tabs when data is written to file"

	^'9\',  (self today - 3 days) printString ,' \NewAccount\Roger Whitney\Normal \$10.00
4\',  (self today - 1 days) printString ,'\Withdrawal\$15.00
3\',  (self today - 2 days) printString ,'\Deposit\Cash\$30.00'.</body>
</methods>

<methods>
<class-id>BankAccountSampleTests</class-id> <category>private</category>

<body package="(none)" selector="createFile:">createFile: aStringName

	| file fileWrite contents |
	file := aStringName asFilename.
	fileWrite := file writeStream.
	
	[contents := self perform: aStringName asSymbol.
	contents replaceAll: $\ with: Character tab.
	fileWrite nextPutAll: contents]
			ensure: [fileWrite close]</body>

<body package="(none)" selector="today">today

	^Timestamp now</body>
</methods>

</st-source>
