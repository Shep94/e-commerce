import {Google_login} from '@react-oath/google';
import axios from 'axios';

<Google_login
    onSuccess={
        credentialResponse => {
            axios.post('http://localhost:8000/auth/google',{
                access_token = credentialResponse.credential
            }).then(res=>{
                console.log(res.data);
            });
        }
    }
/>