on run query
	try
		tell application "System Events"
			if not (exists process "Music") then
				display notification "Music is not running" with title "Music repeat"
				return "Music is not running"
			end if
		end tell
		tell application "Music"
			set song repeat to off
			set trackName to "No current track"
			set artistName to "Unknown artist"
			try
				set theTrack to current track
				set trackName to name of theTrack as text
				set artistName to artist of theTrack as text
			on error
				set trackName to "No current track"
				set artistName to "Unknown artist"
			end try
			delay 2
			set actualMode to song repeat as text
			if actualMode is "off" then
				set outputText to "repeat none: " & artistName & " - " & trackName
			else
				set outputText to "error: could not confirm repeat none: " & artistName & " - " & trackName
			end if
			display notification outputText with title "Music repeat"
			return outputText
		end tell
	on error errMsg number errNum
		display notification (errNum as text & ": " & errMsg) with title "Music repeat"
		return errMsg as text
	end try
end run
