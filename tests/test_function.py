# Importing the building footprint module
import msfootprint as msf
from pathlib import Path

# Import the boundary: It supports .GPKG, .KML. .SHP, .GEOJSON
boundary_file = Path(
    # "../sample_boundary/test.gpkg"
    "/Users/supath/Downloads/MSResearch/BFootprint/msfootprint/sample_boundary/test.gpkg"
)

out_dir = Path("./BF_output")

# Using 3 letter country ISO code, like 'USA', 'NPL', 'CHN', 'SAU' etc
countryISO = "USA"

# msf.BuildingFootprintwithISO(countryISO, boundary_file, out_dir)

#Sometimes it needs your earth-engine projectID to access the data even after the credential is authenticated
#that time
geeprojectID = "supathdh"
msf.BuildingFootprintwithISO(countryISO, boundary_file, out_dir, geeprojectID)
