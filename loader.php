<?php

function lsb_decode_with_limit($image_path, $bit_limit) {
    $img = imagecreatefrompng($image_path);
    $width = imagesx($img);
    $height = imagesy($img);

    $message = "";
    $byte = 0;
    $bit_count = 0;
    $total_bits_read = 0;

    for ($y = 0; $y < $height; $y++) {
        for ($x = 0; $x < $width; $x++) {

            $rgb = imagecolorat($img, $x, $y);
            echo("\n");
            $channels = [
                ($rgb >> 16) & 0xFF,
                ($rgb >> 8) & 0xFF,
                $rgb & 0xFF
            ];
            print_r($channels);
            foreach ($channels as $channel) {
                if ($total_bits_read >= $bit_limit) {
                    imagedestroy($img);
                    return $message;
                }
                
                $byte = ($byte << 1) | ($channel & 1);
                
                $bit_count++;
                $total_bits_read++;

                if ($bit_count == 8) {
                    $message .= chr($byte);
                    $byte = 0;
                    $bit_count = 0;
                }
            }
        }
    }

    imagedestroy($img);
    return $message;
}

echo lsb_decode_with_limit("encoded.png", 17136);

?>
