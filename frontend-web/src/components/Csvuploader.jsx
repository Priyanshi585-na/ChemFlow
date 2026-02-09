import React, { useEffect, useState } from "react";
import { authFetch } from "./api";

const CsvUploader = () => {
    const [file, setfile] = useState(null)
    const[message, setmessage] = useState('')


    const handlefile = (e) => {
        const selected = e.target.files[0];
        if (selected) {
            setfile(selected);
        }
    }


    const handleSubmit = async () => {
        const formData = new FormData();
        formData.append("csv_file", file)

        try {

            const response = await authFetch("http://127.0.0.1:8000/upload/", {
                method: 'POST',
                body: formData
            });

            const json = await response.json();
            if (json.success) {
                setmessage('Uploaded')
            }
            else {
                setmessage("Failed by api")
            }
        }
        catch (err) {
            setmessage("failed by catch")
        }
    };


    return (
        <>
            <input type="file" name="csv" id="csv" accept=".csv" onChange={handlefile} />
            <button onClick={handleSubmit}>Upload</button>

            <p>{message}</p>
        </>
    );
};

export default CsvUploader;