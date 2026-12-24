on run query
	try
		tell application "System Events"
			if not (exists process "Music") then
				display notification "Music is not running" with title "Music repeat"
				return "Music is not running"
			end if
		end tell
		tell application "Music"
			set theTrack to current track
			set trackName to name of theTrack as text
			set artistName to artist of theTrack as text
			set outputText to "repeat none: " & artistName & " - " & trackName
			set song repeat to off
			display notification outputText with title "Music repeat"
			return outputText
		end tell
	on error errMsg number errNum
		display notification (errNum as text & ": " & errMsg) with title "Music repeat"
		return errMsg as text
	end try
end run
