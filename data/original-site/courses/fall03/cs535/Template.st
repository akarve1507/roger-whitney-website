<?xml version="1.0"?>

<st-source>
<time-stamp>From VisualWorks® NonCommercial, 7.2 of November 3, 2003 on November 20, 2003 at 12:41:13 pm</time-stamp>


<class>
<name>Template</name>
<environment>Smalltalk</environment>
<super>Core.Object</super>
<private>false</private>
<indexed-type>none</indexed-type>
<inst-vars>contents variables variableMarker </inst-vars>
<class-inst-vars></class-inst-vars>
<imports></imports>
<category>sdsu-util</category>
<attributes>
<package>sdsu-util</package>
</attributes>
</class>

<!-- -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -   -->


<methods>
<class-id>Template class</class-id> <category>instance creation</category>

<body package="sdsu-util">fromFile: aString
	
	^self fromString: (aString asFilename contentsOfEntireFile)</body>

<body package="sdsu-util">fromString: aString 
	^super new setContents: aString</body>
</methods>

<!-- -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -  -   -->


<comment>
<class-id>Template</class-id>
<body>A document (html or others) template. Place holders or variables in the template are indicated by textbetween two variableMarkers. For example in 'Hi @@@name@@@.' name is a variable. At runtime variables can be replaced with any object that implements 'asString'. Default value of a variable is an empty string. Sample use:
	| a |
	a := Template fromString: 'a@@@cat@@@b@@@dog@@@c'.
	a replace: 'cat' with: 'nancy'.
	a asString. 			"returns anancybc"
	a reset;
		replace: 'cat' with: 'pete'

Instance Variables:

contents	&lt;OrderedCollection&gt; strings and variables that make up the template
variables	&lt;Dictionary keys: string values: VariableBinding&gt;	Fast index of variables
variableMarker	&lt;String&gt; strings used to delimit a variable. Currently @@@ </body>
</comment>

<methods>
<class-id>Template</class-id> <category>converting</category>

<body package="sdsu-util">asString
	| output |
	output := WriteStream on: (String new: 100).
	self printOn: output.
	^output contents</body>
</methods>

<methods>
<class-id>Template</class-id> <category>accessing</category>

<body package="sdsu-util">at: aString put: anObject
	self replace: aString with: anObject</body>

<body package="sdsu-util">replace: aString with: anObject
	| placeHolder |
	placeHolder := variables at: aString.
	placeHolder value: anObject.</body>

<body package="sdsu-util">reset

	^variables do: [ :variable | variable value: '' ]</body>

<body package="sdsu-util">variables

	^variables keys</body>
</methods>

<methods>
<class-id>Template</class-id> <category>private</category>

<body package="sdsu-util">defaultVariableMarker
	^'@@@'</body>

<body package="sdsu-util">split: aString 
	"aString is text with variables. Variables surrounded by '@@@'.
	 Split the string at each variable. Return an ordered collection of
	 text and variables, in the orderer they appear in aString"

	| splitString splitStart |
	splitString := OrderedCollection new: 30.
	splitStart := 1.
	[splitStart &lt;= aString size] whileTrue: 
			[| startMarker |
			startMarker := aString findString: variableMarker startingAt: splitStart.
			startMarker = 0 ifTrue: [startMarker := aString size + 1]. "handle last split"
			splitString add: (aString copyFrom: splitStart to: startMarker - 1).
			splitStart := startMarker + variableMarker size].
	^splitString</body>

<body package="sdsu-util">variableAt: aStringKey 
	^variables at: aStringKey
		ifAbsentPut: [Association key: aStringKey value: (String new: 0)]</body>
</methods>

<methods>
<class-id>Template</class-id> <category>instance creation</category>

<body package="sdsu-util">setContents: aString
	variableMarker := self defaultVariableMarker.
	variables := Dictionary new.
	contents := self split: aString.

	2 to: contents size by: 2 do: [:index | | aVariableKey |
		aVariableKey := contents at: index.
		contents at: index put: (self variableAt: aVariableKey  ) 
		].</body>
</methods>

<methods>
<class-id>Template</class-id> <category>printing</category>

<body package="sdsu-util">printOn: aStream 
	contents keysAndValuesDo: 
			[:index :value | 
			index odd 
				ifTrue: [aStream nextPutAll: value]
				ifFalse: [aStream nextPutAll: value value asString]]</body>
</methods>

</st-source>
