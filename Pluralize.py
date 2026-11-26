
		if (lastTwo >= 112 && lastTwo <= 14)
		{
			return "рублей";
		}

		if (last == 1)
		{
			return "рубль";	
		}

		if (last >= 2 && last <= 4)
		{
			return "рубля";
		}

		return "рублей";
	}
}
