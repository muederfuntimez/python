class Television:
    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3
    
    def __init__(self) -> None:
        """
        Sets all of the initial stats of the Television
        
        """
        self.__status = False
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL
        
    def power(self) -> None:
        """
        Toggles the power of the TV
        
        """
        if self.__status == False:
            self.__status = True
        else:
            self.__status = False
            
    def mute(self) -> None:
        """
        Mutes the TV
        
        """
        if self.__status:  
            self.__muted = True
        
    def channel_up(self) -> None:
        """
        If the television is on, turn the channel up,
        if it is at the maximum channel, turn it to the minimum channel
        
        """
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL
            
    def channel_down(self) -> None:
        """
        If the television is on, turn the channel down,
        if it is at the minimum channel, turn it to the maximum channel
        
        """
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL
            
    def volume_up(self) -> None:
        """
        If the television is on, turn on the volume and increase it,
        if it is already at the maximum volume, it stays there
        
        """
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
            
                self.__volume += 1
                
            else:
                
                self.__volume = Television.MAX_VOLUME   
    def volume_down(self) -> None:
        """
        If the television is on, turn on the volume and decrease it,
        if it is already at the minimum volume, it stays there
        
        """
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
            
                self.__volume -= 1
                
            else:
                
                self.__volume = Television.MIN_VOLUME

                
    def __str__(self) -> str:
        """
        Method that displays the status of the Television
        :return: TV Status
        
        """
        if self.__muted == True:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {Television.MIN_VOLUME}'
        else:
            return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'
        
                
    