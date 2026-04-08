
public class AudioFile {
	
	// Attribute (private)
	private String pathname;
	private String filename;
	private String author;
	private String title;
	
	// Konstruktor
	public AudioFile() {
		
	}
	
	// Methoden
	public void parsePathname(String path) {
		// Check ob dat Dingen leer ist
		if (path.isEmpty()) {
			pathname = "";
			filename = "";
			return;
		}
			
		// OS Check 1 für Windows, 2 für Linux
		int os;
		if (path.contains("\\")) {
			os = 1;
		} else {
			os = 2;
		}
		
		//Win Pathbereinigung
		if (os == 1) {
			String pathCleaned = path.replace("\\\\", "\\");
			int lastBackSlash = pathCleaned.lastIndexOf("\\");
			pathname = pathCleaned.substring(0, lastBackSlash + 1);
			filename = pathCleaned.substring(lastBackSlash + 1);
			return;
		} 
		// Doppelte // bereinigung
		String pathCleaned = path.replace("//", "/");
		int lastSlash = pathCleaned.lastIndexOf("/");
		pathname = pathCleaned.substring(0, lastSlash + 1);
		filename = pathCleaned.substring(lastSlash + 1);
		return;
	}
	
	public void parseFilename(String filename) {
		int seperator = filename.lastIndexOf("-");
		author = filename.substring(0, seperator + 1);
		title = filename.substring(seperator + 1);
	}
	
	public String getPathname() {
		return pathname;
	}
	
	public String getFilename() {
		return filename;	
	}
	
	public String getAuthor() {
		return author;
	}
	
	public String getTitle() {
		return title;
	}
	
}
