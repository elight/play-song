on run query
	try
		tell application "System Events"
			if not (exists process "Music") then
				display notification "Music is not running" with title "Music suggest less"
				return "Music is not running"
			end if
		end tell
		tell application "Music"
			set theTrack to current track
			set trackName to name of theTrack as text
			set artistName to artist of theTrack as text
			set trackLabel to artistName & " - " & trackName
			set trackID to database ID of theTrack
			try
				set targetTrack to first track of library playlist 1 whose database ID is trackID
			on error
				set outputText to "error: current track is not in your library: " & trackLabel
				display notification outputText with title "Music suggest less"
				return outputText
			end try

			set favorited of targetTrack to false
			set disliked of targetTrack to true
			delay 2
			set actualFavorite to favorited of targetTrack
			set actualDisliked to disliked of targetTrack

			if actualFavorite is false and actualDisliked is true then
				set outputText to "suggest less: " & trackLabel
				display notification outputText with title "Music suggest less"
				return outputText
			else
				set outputText to "error: could not confirm suggest less: " & trackLabel
				display notification outputText with title "Music suggest less"
				return outputText
			end if
		end tell
	on error errMsg number errNum
		display notification (errNum as text & ": " & errMsg) with title "Music suggest less"
		return errMsg as text
	end try
end run
